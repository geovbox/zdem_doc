"""
Add custom filters to the Jinja2 environment.
"""
import hashlib

from sphinx.jinja2glue import BuiltinTemplateLoader


def _filemd5(file):
    """
    Return the MD5 hash of the file contents.
    """
    with open(file, "r") as fp:
        data = fp.read()
        return hashlib.md5(data.encode()).hexdigest()


class MyTemplateBridge(BuiltinTemplateLoader):
    """
    Inherit from the default template bridge and add custom filters.
    """

    def init(self, builder, theme=None, dirs=None):
        # 与 BuiltinTemplateLoader.init 签名保持一致：HTML builder 会传 theme，
        # 而 sphinxcontrib.datatemplates 在 LaTeX 等无模板的 builder 下只传 builder
        super().init(builder, theme, dirs)
        # Add custom filters
        self.environment.filters["filemd5"] = _filemd5
