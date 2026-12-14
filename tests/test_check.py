from check import check, problems


def test_shipped_manifest_passes():
    assert check("manifests/app.yaml") == []


def test_weak_deployment_fails():
    weak = {"kind": "Deployment", "spec": {"template": {"spec": {"containers": [{"name": "a"}]}}}}
    assert len(problems(weak)) == 5
