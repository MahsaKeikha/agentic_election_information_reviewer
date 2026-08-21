from orchestration.orchestrator import run
def test_run(): assert run({'claim':'x'})['system']=='F149'
