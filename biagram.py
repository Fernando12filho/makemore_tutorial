import torch
import matplotlib.pyplot as plt
from pathlib import Path

names = open('names.txt', 'r').read().splitlines()

#creating tensor
N = torch.zeros((27,27), dtype = torch.int32)
chars = sorted(list(set(''.join(names))))
stoi = {s:i+1 for i, s in enumerate(chars)}
stoi['.'] = 0
itos = {i:s for s,i in stoi.items()}

for w in names:
    chs = ['.'] + list(w) + ['.']
    for ch1, ch2 in zip(chs, chs[1:]):
        ix1 = stoi[ch1]
        ix2 = stoi[ch2]
        N[ix1, ix2] +=1 
        
plt.figure(figsize=(16,16))    
plt.imshow(N, cmap='Blues')
for i in range(27):
    for j in range(27):
        chstr = itos[i] + itos[j]
        plt.text(j, i, chstr, ha="center", va="bottom", color='gray')
        plt.text(j, i, N[i, j].item(), ha="center", va="top", color='gray')
plt.axis('off')

# Save to one fixed file; reruns overwrite this file instead of creating new ones.
output_path = Path(__file__).with_name('bigram_heatmap.png')
plt.savefig(output_path, bbox_inches='tight', dpi=150)
print(f"Image updated at: {output_path}")

# Also display it when running locally.
plt.show()