"""Tests for memory leaks in C extension modules."""

from personal_testing_tools.psleak import MemoryLeakTestCaseExt
from personal_testing_tools.tmp_file import (
    TmpDir,
    TmpFile,
    TmpFileInDirInput,
    TmpFileInput,
)

from personal_simple_tcl_minifier.parse import tcl_minify_file, tcl_minify_folder

_SAMPLE_TCL: bytes = b" set   a   1\n" * 80


class TestLeaks(MemoryLeakTestCaseExt):
    warmup_times = 1

    times = 40

    retries = 4

    def test_tcl_minify_file(self) -> None:
        with TmpFile(TmpFileInput("三島", _SAMPLE_TCL)) as tmp_file:
            self.execute(tcl_minify_file, tmp_file)

    def test_tcl_minify_folder(self) -> None:

        file1 = TmpFileInDirInput("a.abc", _SAMPLE_TCL)
        file2 = TmpFileInDirInput("a.tcl", _SAMPLE_TCL, rel_dir_path="tcl/tcl8.4")
        file3 = TmpFileInDirInput("a.tm", _SAMPLE_TCL, rel_dir_path="tk")

        with TmpDir([file1, file2, file3]) as tmp_dir:
            self.execute(tcl_minify_folder, tmp_dir)

    def test_tcl_minify_folder_does_not_exist(self) -> None:
        def _inner() -> None:
            try:
                tcl_minify_folder("abcdef12345678901234567890" * 10)
            except OSError:
                pass

        self.execute(_inner)
