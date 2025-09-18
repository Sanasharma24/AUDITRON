import tempfile
from pathlib import Path

import pytest

import auditron
from tests.registry.module_utils import PythonFile, PythonModule, TmpModule

SINGLE_FILE_MODULE = PythonModule(
    module_name="my_mocked_module",
    init_content="""
import auditron

def _do_test():
  return True

@auditron.test()
def my_test():
  return _do_test()
    """,
    files=[],
)

MULTIPLE_FILES_MODULE = PythonModule(
    module_name="my_mocked_module",
    init_content="""
from .test import my_test

__all__ = [
    "my_test"
]
    """,
    files=[
        PythonFile(
            relative_path="test.py",
            content="""
import auditron
from .test_utils import do_test

@auditron.test()
def my_test():
  return do_test()
            """,
        ),
        PythonFile(
            relative_path="test_utils.py",
            content="""
def do_test():
  return True
            """,
        ),
    ],
)


@pytest.mark.parametrize(
    "module_def",
    [SINGLE_FILE_MODULE, MULTIPLE_FILES_MODULE],
)
def test_load_external_module(module_def):
    with tempfile.TemporaryDirectory() as tmp_test_folder:
        with TmpModule(module_def) as module:
            assert module.my_test().execute()

            module.my_test.save(tmp_test_folder)
            meta = module.my_test.meta

        del module

        my_test = auditron.auditronTest.load(Path(tmp_test_folder), meta.uuid, meta)
        assert my_test().execute()
