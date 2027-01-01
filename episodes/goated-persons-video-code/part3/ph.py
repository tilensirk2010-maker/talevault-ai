import os;os.chdir('/tmp/claude-0/s/190609863419/scratchpad/tts')
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin')
for w in ['His name is Erling Haaland.','Charles Ryu.','Cristiano Ronaldo.','Roger Federer.','Rafael Nadal.','Aristotle.','Edna','Dortmund.','heptathlon','Alexander the Great.','Reagan','Wimbledon.','one meter sixty three','Lisbon','coal mine']:print(w,k.tokenizer.phonemize(w,'en-us'))
