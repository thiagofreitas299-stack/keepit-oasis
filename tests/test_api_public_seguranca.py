import importlib, sys, pathlib, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from fastapi.testclient import TestClient


def _app(tmp):
    import api_public
    importlib.reload(api_public)
    api_public.DB_PATH = pathlib.Path(tmp) / "agents.json"
    api_public.WAITLIST_PATH = pathlib.Path(tmp) / "wl.json"
    api_public._REG_HITS.clear()
    return api_public, TestClient(api_public.app)


def test_cadastro_tem_limite_por_ip():
    with tempfile.TemporaryDirectory() as d:
        m, c = _app(d)
        codes = [c.post("/v1/agents/register", json={"name": f"a{i}"}).status_code for i in range(8)]
        assert codes[:5] == [201] * 5 and 429 in codes[5:]


def test_campos_com_limite():
    with tempfile.TemporaryDirectory() as d:
        m, c = _app(d)
        assert c.post("/v1/agents/register", json={"name": "x" * 500}).status_code == 422
        assert c.get("/v1/agents?limit=100000").status_code == 422
