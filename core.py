def evaluate(data):
    if not isinstance(data,dict) or set(data) != {'proposed', 'required'}: raise ValueError("fields")
    required = data['required']
    proposed = data['proposed']
    return {'missing':sorted(set(required)-set(proposed)),'undersized':sorted(k for k,v in required.items() if k in proposed and proposed[k]<v)}
