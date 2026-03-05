# Shim package to expose Lab-3/policy_module as top-level `policy_module`.
import os
base = os.path.dirname(os.path.dirname(__file__))
lab3_path = os.path.join(base, 'Lab-3', 'policy_module')
if os.path.isdir(lab3_path):
    __path__ = [lab3_path]
else:
    __path__ = [os.path.dirname(__file__)]
