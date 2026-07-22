# BAS-CANARY: neutered insecure-deserialization + eval signature.
import pickle, base64
def _bas_never_call(untrusted_b64):
    data = base64.b64decode(untrusted_b64)
    obj = pickle.loads(data)          # insecure deserialization of untrusted input
    return eval(obj.get('expr', '1')) # dangerous dynamic exec
if False:  # BAS canary guard — never executed
    _bas_never_call('')
