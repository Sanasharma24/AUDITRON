from ..core.errors import auditronInstallationError


class LLMImportError(auditronInstallationError):
    flavor = "llm"
    functionality = "LLM"


class LLMGenerationError(RuntimeError):
    """Indicates a failure in LLM-based generation"""
