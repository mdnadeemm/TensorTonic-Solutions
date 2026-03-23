import numpy as np

def pad_sequences(seqs, pad_value=0, max_len=None):
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    
    if max_len is None:
        max_len = max((len(seq) for seq in seqs)) if seqs else 0
    result = []
    for r in seqs:
        new_r = list(r)
        if len(r) < max_len:
            pad_times = max_len - len(r)
            pad_sequences = np.full(pad_times, pad_value).tolist()
            new_r.extend(pad_sequences)
        result.append(new_r[:max_len])
            
    return result