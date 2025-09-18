import logging

import auditron


def test_auditron_log_level():
    assert (
        logging.getLogger(auditron.__name__).level == logging.INFO
    ), "auditron log level should be set to INFO when importing auditron"


def test_other_package_log_level_unset():
    assert (
        logging.getLogger(auditron.llm.client.__name__).level == logging.NOTSET
    ), "Non auditron package log level should't be touched by auditron (NOTSET)"


def test_root_log_level_default_warning():
    assert logging.getLogger().level == logging.WARNING, "Root package log level should be set to WARNING by default"
