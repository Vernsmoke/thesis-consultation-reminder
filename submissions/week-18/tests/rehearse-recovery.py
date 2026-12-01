from pathlib import Path
import importlib.util,json,subprocess
ROOT=Path(__file__).resolve().parents[3]
spec=importlib.util.spec_from_file_location('w16',ROOT/'submissions/week-16/tests/run_week16_evaluation.py')
module=importlib.util.module_from_spec(spec)
import sys
sys.modules['w16']=module
spec.loader.exec_module(module)
record=module.dependency_failure(ROOT,'C:/xampp/php/php.exe')
status,body=module.http_status('http://127.0.0.1:8000/ready')
record['main_environment_after_fixture']={'status':status,'body':body}
record['passed']=record['passed'] and status==200
record['source']='Week18 working tree based on a63da6e; reuses isolated Week16 fixture without running its workloads or writing old outputs'
(ROOT/'submissions/week-18/tests/recovery-results.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
if not record['passed']:raise SystemExit(1)
