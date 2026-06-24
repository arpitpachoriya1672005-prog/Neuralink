import pandas as pd
from typing import List, Dict, Any, Tuple

class TrajectoryEngine:
    MOVEMENT_THRESHOLD = 0.5
    SMOOTHING_WINDOW = 5
    CHUNK_COUNT = 8
    MIN_SEGMENT_LENGTH = 5

    @classmethod
    def transform_velocities(cls, raw_df: pd.DataFrame) -> Tuple[pd.DataFrame, List[pd.DataFrame]]:
        df = raw_df.copy()
        
        # Eliminate vertical drift per requirements
        df['velocity_y'] = 0.0
        
        # Integrate velocity to find position
        df['pos_x'] = df['velocity_x'].cumsum()
        df['pos_y'] = df['velocity_y'].cumsum()
        
        # Baseline adjustment
        df['pos_x'] = df['pos_x'] - df['pos_x'].min()
        
        # Noise reduction
        df['smooth_x'] = df['pos_x'].rolling(window=cls.SMOOTHING_WINDOW, min_periods=1).mean()
        
        # Movement state detection
        df['is_active'] = df['velocity_x'].abs() > cls.MOVEMENT_THRESHOLD
        
        # Segment extraction
        state_transitions = (df['is_active'] != df['is_active'].shift()).cumsum()
        df['segment_group'] = state_transitions
        
        valid_segments = []
        for _, group_data in df.groupby('segment_group'):
            if group_data['is_active'].iloc[0] and len(group_data) >= cls.MIN_SEGMENT_LENGTH:
                valid_segments.append(group_data.copy())
                
        return df, valid_segments

    @classmethod
    def generate_symbolic_representation(cls, segment: pd.DataFrame) -> Dict[str, Any]:
        total_displacement = segment['pos_x'].max() - segment['pos_x'].min()
        size_of_segment = len(segment)
        
        if size_of_segment < cls.CHUNK_COUNT:
            symbol_sequence = "_" * cls.CHUNK_COUNT
        else:
            bin_capacity = size_of_segment // cls.CHUNK_COUNT
            symbols = []
            
            for index in range(cls.CHUNK_COUNT):
                slice_df = segment.iloc[index * bin_capacity : (index + 1) * bin_capacity]
                avg_magnitude = slice_df['velocity_x'].abs().mean()
                
                if avg_magnitude > 1.5:
                    symbols.append("▲")
                elif avg_magnitude > 0.5:
                    symbols.append("△")
                else:
                    symbols.append("_")
            symbol_sequence = "".join(symbols)
            
        return {
            "displacement": round(total_displacement, 2),
            "signature": symbol_sequence,
            "sample_count": size_of_segment
        }
