#!/usr/bin/env python
# -*- coding: utf-8 -*-
# zdem 手册配置文件
#
# 1. http://www.sphinx-doc.org/en/stable/config.html
# 2. http://www.sphinx-doc.org/en/stable/latex.html

import os
import sys
import datetime
import json
sys.path.insert(0, os.path.abspath('_extensions'))

# -- General configuration ------------------------------------------------
needs_sphinx = '5.0'
source_suffix = '.rst'
source_encoding = 'utf-8-sig'
nitpicky = True
numfig = True
language = 'zh_CN'
today_fmt = u'%Y年%m月%d日'
exclude_patterns = []

highlight_language = 'bash'
pygments_style = 'sphinx'
show_authors = False
todo_include_todos = True

extensions = [
    'sphinx.ext.intersphinx',
    'sphinx.ext.todo',
    'sphinx.ext.mathjax',
    'sphinx.ext.ifconfig',
    'sphinx.ext.githubpages',
    'sphinx_cjkspace.cjkspace',
    "sphinx.ext.extlinks",
    "sphinx_design",
    "sphinxcontrib.datatemplates",
]
mathjax_path = 'https://cdn.bootcss.com/mathjax/2.7.0/MathJax.js?config=TeX-AMS-MML_HTMLorMML'

# -- Project configuration ------------------------------------------------
master_doc = 'index'
project = u'ZDEM手册'
copyright = '2019 - {}, ZDEM'.format(datetime.date.today().year)
author = u'李长圣'
# version：手册版本号，决定部署目录（/2.4/）、侧栏下拉框、PDF 页眉和 PDF 元数据标题
# release：完整版本号，只显示在网页首页标题和 PDF 封面上；正式发布时改为与 version 相同
version = '2.4'
release = '2.4beta'
rst_prolog = '''
.. |zdem_latest_release| replace:: 2.2 
.. |zdem_latest_release_date| replace:: 2022-05-11
'''

# -- Options for HTML output ----------------------------------------------
html_theme = 'sphinx_rtd_theme'
templates_path = ['_templates']
# 自定义模板桥，为 Jinja2 增加 filemd5 过滤器（gallery.tmpl 使用）
template_bridge = 'templatebridge.MyTemplateBridge'
html_title = project
html_logo = None
html_favicon = "_static/favicon.ico"
html_static_path = ['_static']
html_css_files = ['custom.css']
html_extra_path = ['CNAME']
html_last_updated_fmt = u'%Y年%m月%d日'
html_secnumber_suffix = ' '  # default is '.'
html_search_language = 'zh'
html_theme_options = {
    'canonical_url': 'https://doc.geovbox.com/latest/',
    'prev_next_buttons_location': 'both',
    'sticky_navigation': False,
}

# 手册各版本列表，仓库根目录的 versions.json 是唯一来源（部署时也会发布到站点根目录）
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'versions.json'), encoding='utf-8') as fp:
    doc_versions = json.load(fp)

# set site url of the image gallery for different use cases
if os.getenv("GITHUB_ACTIONS"):  # Build by GitHub Actions
    siteurl_for_gallery = f"https://doc.geovbox.com/{version}"
    basedir_for_gallery = "source/"
elif os.getenv("READTHEDOCS"):  # Preview PRs powered by ReadTheDocs
    siteurl_for_gallery = os.getenv("READTHEDOCS_CANONICAL_URL")
    basedir_for_gallery = "./"
else:  # build locally
    siteurl_for_gallery = ""
    basedir_for_gallery = "source/"

html_context = {
    'display_github': True,
    'github_user': 'geovbox',
    'github_repo': 'zdem_doc',
    'github_version': 'master',
    'conf_py_path': '/source/',
    'theme_vcs_pageview_mode': 'blob',
    'metatags': '<meta name="msvalidate.01" content="C8D87DC3FFCED00C7F2FC8FD35051386" />',
        # Passed to sphinxcontrib.datatemplates
    "siteurl": siteurl_for_gallery,
    "basedir": basedir_for_gallery,
    # 侧栏版本切换的后备列表（线上优先读取站点根目录的 /versions.json）
    'doc_versions': doc_versions,
    
     "menu_links": [
        (
            '<i class="fa fa-download fa-fw"></i> PDF版本手册',
            f"https://doc.geovbox.com/{version}/zdem_doc.pdf",
        ),
        (
            '<i class="fa fa-globe fa-fw"></i> 官网',
            "https://geovbox.com",
        ),
        (
            '<i class="fa fa-envelope fa-fw"></i> 联系我们',
            "https://geovbox.com/about/"
        ),
    ],
}

# -- Options for LaTeX output ---------------------------------------------
latex_engine = "xelatex"
latex_documents = [
    (master_doc, 'zdem_doc.tex', "{} {}".format(project, version), author, 'ctexbook'),
]
latex_logo = None
latex_toplevel_sectioning = 'chapter'
latex_additional_files = ['zdem_style.sty']
latex_elements = {
    'papersize' : 'a4paper',
    'pointsize' : '11pt',
    'extraclassoptions' : 'UTF8,oneside,punct=CCT',
    # 页眉、PDF 元数据标题用 version，封面用 release，均取自上面的定义
    'preamble'  : (r'\newcommand{\ZDEMDOCVERSION}{%s}' % version + '\n'
                   + r'\newcommand{\ZDEMDOCRELEASE}{%s}' % release + '\n'
                   + r'\input{zdem_style.sty}'),
    'figure_align' : 'H',
    'geometry'  : r'\usepackage[top=3.0cm, bottom=2.0cm, left=3.5cm, right=2.5cm]{geometry}',
    # customized tableofcontents
    'tableofcontents' : r'''\pdfbookmark[0]{\contentsname}{contents}
                            \tableofcontents
                            \cleardoublepage''',
    'passoptionstopackages': r'\PassOptionsToPackage{dvipsnames, svgnames}{xcolor}',
    # iconpackage=none：不在提示框标题前加 FontAwesome 图标。xdvipdfmx 无法为
    # FontAwesome 字体生成 ToUnicode 映射（会产生警告，复制文字时图标变成乱码）
    'sphinxsetup': r'''VerbatimColor={named}{Lavender},
                       VerbatimBorderColor={named}{Silver},
                       iconpackage=none,
                       ''',
    'fncychap'  : '',   # use default chapter style from ctex
    'babel'     : '',
    'polyglossia': '',
    'fontpkg'   : '',
    'cmappkg'   : '',
    'fontenc'   : '',
    'maketitle' : '\\maketitle',
}


#    'tableofcontents' : r'''\pdfbookmark[0]{\contentsname}{contents}
#                            \tableofcontents
#                            \cleardoublepage
#                            \pdfbookmark[0]{\listfigurename}{lof}
#                            \listoffigures
#                            \cleardoublepage
#                            \pdfbookmark[0]{\listtablename}{lot}
#                            \listoftables
#                            \cleardoublepage''',
