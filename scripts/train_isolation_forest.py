"""
Train Isolation Forest Model for Anomaly Detection
BEGINNER NOTE: This script trains a machine learning model to detect anomalous network flows.
It uses IsolationForest from scikit-learn. Run with: python scripts/train_isolation_forest.py
Training takes about 30 seconds.
"""

import os
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
import pickle
import yaml

# Load configuration
config_path = os.path.join(os.path.dirname(__file__), "..", "backend", "config.yml")
with open(config_path, 'r') as f:
    config = yaml.safe_load(f)

def generate_training_data():
    """
    Generate training data with normal and anomalous flows
    BEGINNER NOTE: In a real system, you would use actual network data.
    For this demo, we generate synthetic data to train the model quickly.
    """
    np.random.seed(42)  # For reproducibility
    
    # Normal flows (majority of data)
    # Normal flows have consistent timing and packet sizes
    normal_flows = []
    for _ in range(100):
        flow = {
            'inter_arrival_time': np.random.normal(0.2, 0.05),  # Consistent timing
            'mean_packet_size': np.random.normal(800, 100),     # Normal packet sizes
            'std_packet_size': np.random.normal(150, 30),       # Low variance
            'flow_duration': np.random.normal(2.5, 0.5),        # Normal duration
            'num_packets': np.random.randint(10, 20),           # Normal packet count
            'label': 0  # Normal
        }
        normal_flows.append(flow)
    
    # Anomalous flows (suspicious patterns)
    # Anomalous flows have irregular timing, unusual packet sizes, or extreme durations
    anomalous_flows = []
    for _ in range(20):
        flow = {
            'inter_arrival_time': np.random.choice([
                np.random.exponential(0.5),  # Bursty traffic
                np.random.uniform(0.01, 0.05),  # Very fast
                np.random.uniform(1.0, 3.0),    # Very slow
            ]),
            'mean_packet_size': np.random.choice([
                np.random.normal(1500, 50),   # Large packets
                np.random.normal(64, 10),     # Very small packets
                np.random.uniform(200, 2000), # Highly variable
            ]),
            'std_packet_size': np.random.choice([
                np.random.normal(500, 100),   # High variance
                np.random.normal(10, 5),      # Very low variance (suspicious)
            ]),
            'flow_duration': np.random.choice([
                np.random.exponential(0.5),   # Very short
                np.random.uniform(10, 30),    # Very long
            ]),
            'num_packets': np.random.choice([
                np.random.randint(1, 5),      # Very few packets
                np.random.randint(50, 100),   # Many packets
            ]),
            'label': 1  # Anomalous
        }
        anomalous_flows.append(flow)
    
    # Combine and convert to DataFrame
    all_flows = normal_flows + anomalous_flows
    df = pd.DataFrame(all_flows)
    
    # Extract features (X) and labels (y)
    feature_columns = ['inter_arrival_time', 'mean_packet_size', 'std_packet_size', 
                      'flow_duration', 'num_packets']
    X = df[feature_columns].values
    y = df['label'].values
    
    return X, y, feature_columns

def train_model(X, y):
    """
    Train Isolation Forest model
    BEGINNER NOTE: IsolationForest is an unsupervised learning algorithm that detects outliers.
    It works by isolating observations that are different from the majority.
    """
    print("Training Isolation Forest model...")
    
    # IsolationForest parameters
    # contamination: proportion of outliers (we expect about 20/120 = 0.17)
    # random_state: for reproducibility
    model = IsolationForest(
        contamination=0.17,
        random_state=42,
        n_estimators=100,
        max_samples='auto',
        n_jobs=-1
    )
    
    # Train the model
    # Note: IsolationForest is unsupervised, but we have labels for evaluation
    model.fit(X)
    
    # Evaluate (optional, for demonstration)
    predictions = model.predict(X)
    # IsolationForest returns -1 for anomalies, 1 for normal
    # Convert to 0/1 for comparison with labels
    predictions_binary = (predictions == -1).astype(int)
    
    accuracy = np.mean(predictions_binary == y)
    print(f"Training accuracy: {accuracy:.2%}")
    print(f"Detected {np.sum(predictions_binary)} anomalies out of {len(y)} flows")
    
    return model

def save_model(model, filepath):
    """Save trained model to file"""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    with open(filepath, 'wb') as f:
        pickle.dump(model, f)
    
    print(f"Model saved to {filepath}")

def load_model(filepath):
    """Load trained model from file"""
    with open(filepath, 'rb') as f:
        return pickle.load(f)

def predict_anomaly(model, features):
    """
    Predict if a flow is anomalous
    BEGINNER NOTE: Returns anomaly score (-1 for anomaly, 1 for normal)
    and decision function score (lower = more anomalous)
    """
    # Reshape if single sample
    if len(features.shape) == 1:
        features = features.reshape(1, -1)
    
    prediction = model.predict(features)[0]
    score = model.decision_function(features)[0]
    
    # Convert to 0-1 scale (0 = normal, 1 = anomalous)
    # IsolationForest returns negative scores for anomalies
    # Normalize to 0-1 where 1 is most anomalous
    anomaly_score = (1 - score) / 2  # Rough normalization
    anomaly_score = max(0, min(1, anomaly_score))  # Clip to [0, 1]
    
    return prediction, anomaly_score

if __name__ == "__main__":
    print("Generating training data...")
    X, y, feature_columns = generate_training_data()
    
    print(f"Training data shape: {X.shape}")
    print(f"Features: {feature_columns}")
    
    # Train model
    model = train_model(X, y)
    
    # Save model
    model_path = config.get("ml_model_path", "models/model.pkl")
    save_model(model, model_path)
    
    # Test with a few examples
    print("\nTesting model with example flows:")
    test_flows = [
        [0.2, 800, 150, 2.5, 15],  # Normal flow
        [0.01, 1500, 500, 0.5, 2],  # Anomalous flow
        [0.25, 750, 120, 3.0, 18],  # Normal flow
    ]
    
    for i, flow in enumerate(test_flows):
        pred, score = predict_anomaly(model, np.array(flow))
        print(f"Flow {i+1}: Prediction={'Anomaly' if pred == -1 else 'Normal'}, Score={score:.3f}")
    
    print("\nDone! Model is ready to use.")


