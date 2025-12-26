import os
try:
    import win32com.client as win32
except Exception:
    win32 = None


def open_word(path: str) -> bool:
    if win32 is None or not os.path.exists(path):
        return False
    word = win32.gencache.EnsureDispatch('Word.Application')
    word.Visible = True
    word.Documents.Open(path)
    return True


def open_excel(path: str) -> bool:
    if win32 is None or not os.path.exists(path):
        return False
    excel = win32.gencache.EnsureDispatch('Excel.Application')
    excel.Visible = True
    excel.Workbooks.Open(path)
    return True


def export_word_to_pdf(src_path: str, dst_path: str) -> bool:
    if win32 is None or not os.path.exists(src_path):
        return False
    word = win32.gencache.EnsureDispatch('Word.Application')
    doc = word.Documents.Open(src_path)
    doc.SaveAs(dst_path, FileFormat=17)  # wdFormatPDF
    doc.Close()
    word.Quit()
    return os.path.exists(dst_path)

