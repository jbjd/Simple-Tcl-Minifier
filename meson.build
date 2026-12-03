project(
  'personal_simple_tcl_minifier',
  'c',
  meson_version: '>=1.1.0,<2',  # Sync with pyproject.toml
  default_options: [
    'c_std=c23',
    'warning_level=3',
    'buildtype=release',
    'b_lto=true',
    'b_ndebug=if-release'
  ],
  version: files('version.txt'),
)

py = import('python').find_installation(pure: false)

min_python_version = '3.12'  # Sync with pyproject.toml

python_version = py.language_version()
if python_version.version_compare(f'<@min_python_version@')
  error(f'Python version @python_version@ is below supported minimum: @min_python_version@')
endif

cc = meson.get_compiler('c')
if not get_option('dist')
    add_project_arguments(cc.get_supported_arguments('-march=native'), language: 'c')
    add_project_arguments(cc.get_supported_arguments('-mtune=native'), language: 'c')
    if not get_option('windows-force-utf16') and build_machine.kernel() == 'nt'
        res = run_command(py, ['-c', 'import ctypes; print(ctypes.windll.kernel32.GetACP() == 65001)'], check: true)
        if res.stdout().strip() == 'True'
            message('''
-------
WARNING: Will compile using UTF-8 file paths since it seems UTF-8 support is enabled in windows settings. If you have issues, set windows-force-utf16 to false
-------
''')
            add_project_arguments('-DPTCL_UTF8', language: 'c')
        endif
    endif
endif

py.install_sources(
  [
    'personal_simple_tcl_minifier/__init__.py',
    'personal_simple_tcl_minifier/parse.pyi',
  ],
  subdir: 'personal_simple_tcl_minifier',
)

py.extension_module(
    'parse',
    'personal_simple_tcl_minifier/c_extensions/python_modules/parse.c',
    'personal_simple_tcl_minifier/c_extensions/parse.c',
    install: true,
    subdir: 'personal_simple_tcl_minifier',
)
