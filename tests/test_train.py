from src.train import train

def test_dry_run():
    assert train(dry_run=True)

