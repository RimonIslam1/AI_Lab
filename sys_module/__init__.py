# Shim package to allow importing `sys_module` from workspace root.
# It redirects the package to the real implementation under `Lab-3/sys_module`.
import os

base = os.path.dirname(os.path.dirname(__file__))  # workspace root
lab3_path = os.path.join(base, 'Lab-3', 'sys_module')

# if the Lab-3/sys_module directory exists, expose it as this package's path
if os.path.isdir(lab3_path):
    __path__ = [lab3_path]
else:
    # fallback to normal behavior
    __path__ = [os.path.dirname(__file__)]
