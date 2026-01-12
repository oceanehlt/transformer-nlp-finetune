import argparse

def train(dry_run=True):
    if dry_run:
        print('Dry run: training simulated')
        return True
    # Insert minimal training steps here
    return True

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    train(dry_run=args.dry_run)
