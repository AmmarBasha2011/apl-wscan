"""مولّد تلقائياً — مكتبة wscan لـ APL.

مكتبة wscan للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wscan، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WSCAN_FUNCS = {
    "وسكان_ليب_استثناء_سكان_استثناء_باراميتير_نوع_خطأ": "wscan.lib.exception.ScanException.ParameterTypeError",
    "وسكان_ليب_استثناء_سكان_استثناء_ريسيت_خطأ": "wscan.lib.exception.ScanException.ResetError",
    "وسكان_ليب_استثناء_سكان_استثناء_سكان_استثناء": "wscan.lib.exception.ScanException.ScanException",
    "وسكان_ليب_استثناء_سكان_استثناء_سيسيون_خطأ": "wscan.lib.exception.ScanException.SessionError",
    "وسكان_ليب_استثناء_سكان_استثناء_فيتش_ريس_خطأ": "wscan.lib.exception.ScanException.FetchResError",
    "وسكان_ليب_استثناء_سكان_استثناء_كونيكت_خطأ": "wscan.lib.exception.ScanException.ConnectError",
    "وسكان_ليب_استثناء_سكان_استثناء_نيتورك_استثناء": "wscan.lib.exception.ScanException.NetworkException",
    "وسكان_ليب_استثناء_سكان_استثناء_وقت_اوت_خطأ": "wscan.lib.exception.ScanException.TimeOutError",
    "وسكان_ليب_استثناء_سكان_استثناء_ونكنون_نيتورك_خطأ": "wscan.lib.exception.ScanException.UnknownNetworkError",
    "وسكان_ليب_تري_دير_تري_دير_تري": "wscan.lib.tree.DirTree.DirTree",
    "وسكان_ليب_تري_دير_تري_دير_تري_آخر_مدى": "wscan.lib.tree.DirTree.DirTree.last_range",
    "وسكان_ليب_تري_دير_تري_دير_تري_أضف": "wscan.lib.tree.DirTree.DirTree.add",
    "وسكان_ليب_تري_دير_تري_دير_تري_برينت_تري": "wscan.lib.tree.DirTree.DirTree.print_tree",
    "وسكان_ليب_تري_دير_تري_دير_تري_برينت_كل_مسار": "wscan.lib.tree.DirTree.DirTree.print_all_path",
    "وسكان_ليب_تري_دير_تري_دير_تري_جلب_نود": "wscan.lib.tree.DirTree.DirTree.get_node",
    "وسكان_ليب_تري_دير_تري_دير_تري_ينوم_تري": "wscan.lib.tree.DirTree.DirTree.enum_tree",
    "وسكان_ليب_تري_نود_تشيلدرين": "wscan.lib.tree.Node.Children",
    "وسكان_ليب_تري_نود_تشيلدرين_أضف": "wscan.lib.tree.Node.Children.add",
    "وسكان_ليب_تري_نود_تشيلدرين_جلب": "wscan.lib.tree.Node.Children.get",
    "وسكان_ليب_تري_نود_نود": "wscan.lib.tree.Node.Node",
    "وسكان_ليب_تري_نود_نود_أضف_تشيلد": "wscan.lib.tree.Node.Node.add_child",
    "وسكان_ليب_تري_نود_نود_جلب_اسم": "wscan.lib.tree.Node.Node.get_name",
    "وسكان_ليب_تري_نود_نود_جلب_ديبث": "wscan.lib.tree.Node.Node.get_depth",
    "وسكان_ليب_تري_نود_نود_جلب_ستاتوس": "wscan.lib.tree.Node.Node.get_status",
    "وسكان_ليب_تري_نود_نود_جلب_فول_مسار": "wscan.lib.tree.Node.Node.get_full_path",
    "وسكان_ليب_تري_نود_نود_ضبط_اكسيس": "wscan.lib.tree.Node.Node.set_access",
    "وسكان_ليب_تري_نود_نود_ضبط_بارينت": "wscan.lib.tree.Node.Node.set_parent",
    "وسكان_ليب_تري_نود_نود_ضبط_ستاتوس": "wscan.lib.tree.Node.Node.set_status",
    "وسكان_ليب_تري_نود_نود_هل_اكسيس": "wscan.lib.tree.Node.Node.is_access",
    "وسكان_ليب_تري_نود_نود_هل_روت": "wscan.lib.tree.Node.Node.is_root",
    "وسكان_ليب_تري_نود_نود_هل_ليف": "wscan.lib.tree.Node.Node.is_leaf",
    "وسكان_ليب_تري_نود_نود_يملك_تشيلد": "wscan.lib.tree.Node.Node.has_child",
    "وسكان_ليب_كونترولير_باجيس_باج": "wscan.lib.controller.Pages.Page",
    "وسكان_ليب_كونترولير_باجيس_باج_جلب_تيتل": "wscan.lib.controller.Pages.Page.get_title",
    "وسكان_ليب_كونترولير_باجيس_باج_جلب_تيتل_فروم_بودي": "wscan.lib.controller.Pages.Page.get_title_from_body",
    "وسكان_ليب_كونترولير_كونترولير_كونترولير": "wscan.lib.controller.Controller.Controller",
    "وسكان_ليب_كونترولير_كونترولير_كونترولير_بدء": "wscan.lib.controller.Controller.Controller.start",
    "وسكان_ليب_كونترولير_كونترولير_كونترولير_بروسيس_404": "wscan.lib.controller.Controller.Controller.process_404",
    "وسكان_ليب_كونترولير_كونترولير_كونترولير_برينت_تري": "wscan.lib.controller.Controller.Controller.print_tree",
    "وسكان_ليب_كونترولير_كونترولير_كونترولير_جلب_ريسبونس": "wscan.lib.controller.Controller.Controller.get_response",
    "وسكان_ليب_كونترولير_كونترولير_كونترولير_جيتراندهيكس": "wscan.lib.controller.Controller.Controller.getrandhex",
    "وسكان_ليب_كونترولير_كونترولير_كونترولير_ريبورت": "wscan.lib.controller.Controller.Controller.report",
    "وسكان_ليب_كونترولير_كونترولير_كونترولير_سيس_أغلق": "wscan.lib.controller.Controller.Controller.sess_close",
    "وسكان_ليب_كونترولير_كونترولير_كونترولير_كو_راوتين": "wscan.lib.controller.Controller.Controller.co_routine",
    "وسكان_ليب_كونترولير_كونترولير_كونترولير_هل_404_باجيس": "wscan.lib.controller.Controller.Controller.is_404_pages",
    "وسكان_ليب_يو_ارجومينت_ارجومينت": "wscan.lib.io.Argument.Argument",
    "وسكان_ليب_يو_ارجومينت_ارجومينت_جلب_ارجس": "wscan.lib.io.Argument.Argument.get_args",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت": "wscan.lib.io.ColorOutput.ScanOutput",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_برينت_آخر_سطر": "wscan.lib.io.ColorOutput.ScanOutput.print_lastLine",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_برينت_بانير": "wscan.lib.io.ColorOutput.ScanOutput.print_banner",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_برينت_بروجريس": "wscan.lib.io.ColorOutput.ScanOutput.print_progress",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_برينت_خطأ": "wscan.lib.io.ColorOutput.ScanOutput.print_error",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_برينت_سبيسيال": "wscan.lib.io.ColorOutput.ScanOutput.print_special",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_برينت_معلومات": "wscan.lib.io.ColorOutput.ScanOutput.print_info",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_برينت_معلومات_جرين": "wscan.lib.io.ColorOutput.ScanOutput.print_info_green",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_برينت_هيستوري": "wscan.lib.io.ColorOutput.ScanOutput.print_history",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_برينت_وارنينج": "wscan.lib.io.ColorOutput.ScanOutput.print_warning",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_جديد_سطر": "wscan.lib.io.ColorOutput.ScanOutput.new_line",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_جلب_ستاتوس_كولور": "wscan.lib.io.ColorOutput.ScanOutput.get_status_color",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_ريديريكت_إلى_سيس": "wscan.lib.io.ColorOutput.ScanOutput.redirect_to_sys",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_ريديريكت_إلى_ملف": "wscan.lib.io.ColorOutput.ScanOutput.redirect_to_file",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_يراس": "wscan.lib.io.ColorOutput.ScanOutput.erase",
    "وسكان_ليب_يو_كولور_اوتبوت_سكان_اوتبوت_ين_سطر": "wscan.lib.io.ColorOutput.ScanOutput.inLine",
    "وسكان_مين_مين": "wscan.main.main",
    "وسكان_مين_وسكان": "wscan.main.wscan",
}

WSCAN_CONSTS = {
}

IMPORT_MODULES = ['wscan', 'wscan.lib.controller.Controller', 'wscan.lib.controller.Pages', 'wscan.lib.exception.ScanException', 'wscan.lib.io.Argument', 'wscan.lib.io.ColorOutput', 'wscan.lib.tree.DirTree', 'wscan.lib.tree.Node', 'wscan.main']
IMPORT_CHECK = r"(?<![\w.])(?:wscan)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WSCAN_HELP = [
    "# wscan - مكتبة wscan للغة APL",
]

_WSCAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wscan_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WSCAN_CONSTS:
        return WSCAN_CONSTS[word]
    if word in WSCAN_FUNCS:
        return WSCAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WSCAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WSCAN_TOKEN.sub(_wscan_replace, text)
