import base64,hashlib
from .common import identifier
def run(data):
 encoded=data['base64'];mime=identifier(data['mime'])
 if not isinstance(encoded,str)or len(encoded)>1000000:raise ValueError('size')
 try:raw=base64.b64decode(encoded,validate=True)
 except Exception as e:raise ValueError('base64')from e
 media_type = mime.partition(';')[0].strip().lower()
 textual = media_type.startswith('text/') or media_type == 'application/json'
 if textual:
  try:text=raw.decode('utf8')
  except UnicodeError as e:raise ValueError('invalid_text')from e
  content={'type':'text','text':text,'mimeType':mime}
 else:content={'type':'blob','blob':base64.b64encode(raw).decode('ascii'),'mimeType':mime}
 restored=content['text'].encode('utf8')if textual else base64.b64decode(content['blob'])
 lossy=raw.decode('utf8',errors='replace').encode('utf8')
 return {'content':content,'sha256':hashlib.sha256(raw).hexdigest(),'byte_length':len(raw),'roundtrip_exact':restored==raw,'lossy_text_roundtrip_exact':lossy==raw,'image_structure_validated':False}
