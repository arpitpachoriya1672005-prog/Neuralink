from app.setup import initialize_environment

# Ensure prerequisites are present before heavy imports
initialize_environment()

from app.infrastructure import DataRepository
from app.domain import TrajectoryEngine
from app.ui import VisualizerConsole

def execute_pipeline():
    repo = DataRepository('mouse_velocities.csv')
    dataset = repo.load_trajectory_data()
    
    if dataset is None:
        print(">> Unable to locate or parse 'mouse_velocities.csv'. Pipeline halted.")
        return

    record_count = len(dataset)
    processed_df, active_chunks = TrajectoryEngine.transform_velocities(dataset)
    
    # Generate human-readable diagnostics
    diagnostics = [TrajectoryEngine.generate_symbolic_representation(chunk) for chunk in active_chunks]
    
    # Present findings
    VisualizerConsole.display_metrics(record_count, diagnostics)
    print(">> Invoking graphics subsystem for visual analysis...")
    VisualizerConsole.render_analysis(processed_df, active_chunks)
    
    # User interaction flow
    print("\n" + "*"*65)
    guess = input("Please submit your decoded sequence inference: ").strip().upper()
    
    if guess:
        print(f"\n[ACK] Sequence recorded: {guess}")
        print(f"      To validate, execute: python check_answer.py {guess}")
    else:
        print("\n[WARN] Inference omitted. Rerun pipeline to attempt again.")

if __name__ == '__main__':
    execute_pipeline()
