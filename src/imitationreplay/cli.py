import click
from .recorder import Recorder

@click.group()
def main():
    """ImitationReplay CLI"""
    pass

@main.command()
@click.option('--env', required=True, help='Gymnasium environment ID')
@click.option('--output', default='demos', help='Output directory for recordings')
@click.option('--fps', default=30, help='Frames per second for recording loop')
def record(env, output, fps):
    """Record a new session."""
    click.echo(f"Starting recording for {env} at {fps} FPS...")
    recorder = Recorder(env_id=env, output_dir=output, fps=fps)
    recorder.start_session()

if __name__ == '__main__':
    main()
