import pytest

from auditron.models.automodel import _infer_auditron_cls
from auditron.models.catboost import CatboostModel
from auditron.models.function import PredictionFunctionModel
from auditron.models.huggingface import HuggingFaceModel
from auditron.models.pytorch import PyTorchModel
from auditron.models.sklearn import SKLearnModel
from auditron.models.tensorflow import TensorFlowModel


def pytorch_model():
    from torchtext.models import XLMR_BASE_ENCODER, RobertaClassificationHead

    num_classes = 2
    input_dim = 768

    classifier_head = RobertaClassificationHead(num_classes=num_classes, input_dim=input_dim)
    return XLMR_BASE_ENCODER.get_model(head=classifier_head, load_weights=False).to("cpu")


def tensorflow_model():
    import tensorflow as tf
    from tensorflow import keras

    return tf.keras.Sequential(
        [
            keras.layers.Dense(512, activation="relu", input_shape=(784,)),
            keras.layers.Dropout(0.2),
            keras.layers.Dense(10, activation="softmax"),
        ]
    )


def pyfunc_model():
    import tensorflow as tf
    from tensorflow import keras

    tf_model = tf.keras.Sequential(
        [
            keras.layers.Dense(512, activation="relu", input_shape=(784,)),
            keras.layers.Dropout(0.2),
            keras.layers.Dense(10, activation="softmax"),
        ]
    )

    import mlflow

    model_uri = mlflow.tensorflow.log_model(tf_model, "tensorflow_model").model_uri
    return mlflow.pyfunc.load_model(model_uri)


def huggingface_model():
    from transformers import AutoModelForSequenceClassification

    return AutoModelForSequenceClassification.from_pretrained("camembert-base").to("cpu")


@pytest.mark.memory_expensive
def test_infer_auditron_cls(german_credit_raw_model, german_credit_catboost_raw_model):
    auditron_cls = _infer_auditron_cls(lambda x: x**2)
    assert auditron_cls == PredictionFunctionModel

    auditron_cls = _infer_auditron_cls(german_credit_raw_model)
    assert auditron_cls == SKLearnModel

    auditron_cls = _infer_auditron_cls(german_credit_catboost_raw_model)
    assert auditron_cls == CatboostModel

    auditron_cls = _infer_auditron_cls(pytorch_model())
    assert auditron_cls == PyTorchModel

    try:
        auditron_cls = _infer_auditron_cls(tensorflow_model())
        assert auditron_cls == TensorFlowModel
    except ImportError:
        # Ignore import error from tf
        pass

    auditron_cls = _infer_auditron_cls(huggingface_model())
    assert auditron_cls == HuggingFaceModel
