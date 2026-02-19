import shutil
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def export_for_deployment(output_dir: str = "deployment_bundle"):
    """
    Package essential files for deployment.
    """
    logger.info(f"Creating deployment bundle in {output_dir}...")
    
    output_path = Path(output_dir)
    if output_path.exists():
        shutil.rmtree(output_path)
    output_path.mkdir()
    
    # Files to copy
    dirs_to_copy = ["src", "models", "data/processed"]
    files_to_copy = ["requirements.txt", "Dockerfile", "docker-compose.yml", "params.yaml", ".env.example"]
    
    for d in dirs_to_copy:
        src_dir = Path(d)
        if src_dir.exists():
            dest_dir = output_path / d
            dest_dir.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(src_dir, dest_dir)
            logger.info(f"Copied directory: {d}")
            
    for f in files_to_copy:
        src_file = Path(f)
        if src_file.exists():
            shutil.copy(src_file, output_path / f)
            logger.info(f"Copied file: {f}")
            
    logger.info("✅ Deployment bundle created successfully!")

if __name__ == "__main__":
    export_for_deployment()
