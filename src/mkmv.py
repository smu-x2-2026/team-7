import json
# id | 한글 | 한자어 | 영어 | 부위 | 만드는 근육 | 보기에서 뺄 근육 | 그림 | 처음 | 끝 | 설명
D='''shf|어깨 굽힘|견관절 굴곡|Shoulder flexion|U|deltoid pec|biceps serratus supraspin subscap|sh|5|15|
she|어깨 폄|견관절 신전|Shoulder extension|U|lats deltoid|triceps pec subscap infraspin|sh|5|0|
sha|어깨 벌림|견관절 외전|Shoulder abduction|U|deltoid supraspin|trap serratus infraspin biceps|sha|0|8|
shd|어깨 모음|견관절 내전|Shoulder adduction|U|lats pec|subscap triceps infraspin|sha|8|0|
shi|어깨 안쪽돌림|견관절 내회전|Shoulder internal rotation|U|subscap|pec lats deltoid|shr|7|14|
sho|어깨 가쪽돌림|견관절 외회전|Shoulder external rotation|U|infraspin|deltoid supraspin|shr|7|0|
shh|어깨 수평 모음|견관절 수평내전|Shoulder horizontal adduction|U|pec deltoid|subscap serratus biceps pecmin|shh|2|10|
shx|어깨 수평 벌림|견관절 수평외전|Shoulder horizontal abduction|U|deltoid|infraspin lats triceps trap rhomboids|shh|10|0|
shc|어깨 휘돌림|견관절 회선|Shoulder circumduction|U|||shc|0|16|팔을 크게 돌리는 움직임이에요. 어깨 둘레의 근육이 차례로 함께 일해요.
scu|어깨뼈 올림|견갑골 거상|Scapular elevation|U|trap|rhomboids serratus|scv|3|7|
scd|어깨뼈 내림|견갑골 하강|Scapular depression|U|pecmin|trap serratus lats pec|scv|4|0|
scp|어깨뼈 내밈|견갑골 전인|Scapular protraction|U|serratus|pecmin pec|sch|3|7|
scr|어깨뼈 뒤당김|견갑골 후인|Scapular retraction|U|rhomboids trap|lats|sch|4|0|
scx|어깨뼈 위쪽돌림|견갑골 상방회전|Scapular upward rotation|U|trap serratus|deltoid supraspin|scx|0|8|
scy|어깨뼈 아래쪽돌림|견갑골 하방회전|Scapular downward rotation|U|rhomboids pecmin|lats pec trap|scx|8|0|
elf|팔꿈치 굽힘|주관절 굴곡|Elbow flexion|U|biceps|flexors extensors|el|0|10|
ele|팔꿈치 폄|주관절 신전|Elbow extension|U|triceps|extensors|el|10|0|
pro|아래팔 엎침|전완 회내|Forearm pronation|U|||pro|0|10|손바닥이 뒤나 아래를 보게 돌려요. 주로 만드는 근육: 원엎침근, 네모엎침근
sup|아래팔 뒤침|전완 회외|Forearm supination|U|biceps|extensors|pro|10|0|손바닥이 앞이나 위를 보게 돌려요. 주로 만드는 근육: 손뒤침근, 위팔두갈래근
wrf|손목 굽힘|수관절 굴곡|Wrist flexion|U|flexors||wr|6|13|
wre|손목 폄|수관절 신전|Wrist extension|U|extensors||wr|6|0|
wrr|손목 노쪽 치우침|요측 편위|Wrist radial deviation|U|||wrd|5|9|손을 엄지 쪽으로 기울여요. 주로 만드는 근육: 노쪽손목굽힘근, 긴노쪽손목폄근
wru|손목 자쪽 치우침|척측 편위|Wrist ulnar deviation|U|||wrd|5|0|손을 새끼손가락 쪽으로 기울여요. 주로 만드는 근육: 자쪽손목굽힘근, 자쪽손목폄근
fif|손가락 굽힘|수지 굴곡|Finger flexion|U|||fi|1|10|주로 만드는 근육: 얕은손가락굽힘근, 깊은손가락굽힘근
fie|손가락 폄|수지 신전|Finger extension|U|||fi|10|0|주로 만드는 근육: 손가락폄근
fia|손가락 벌림|수지 외전|Finger abduction|U|||fia|2|7|주로 만드는 근육: 손의 등쪽뼈사이근
fid|손가락 모음|수지 내전|Finger adduction|U|||fia|7|0|주로 만드는 근육: 손의 바닥쪽뼈사이근
tho|엄지 맞섬|무지 대립|Thumb opposition|U|||tho|0|9|엄지 끝을 다른 손가락 끝에 맞대요. 주로 만드는 근육: 엄지맞섬근
hif|엉덩관절 굽힘|고관절 굴곡|Hip flexion|L|iliopsoas quads|sartorius tfl adductors glutmed|hif|0|9|
hie|엉덩관절 폄|고관절 신전|Hip extension|L|glutmax hams|adductors glutmed|hie|0|6|
hia|엉덩관절 벌림|고관절 외전|Hip abduction|L|glutmed|tfl sartorius glutmax piriformis|hia|0|8|
hid|엉덩관절 모음|고관절 내전|Hip adduction|L|adductors|glutmax hams iliopsoas|hia|8|0|
hii|엉덩관절 안쪽돌림|고관절 내회전|Hip internal rotation|L|glutmed tfl|adductors hams|hir|6|12|
hio|엉덩관절 가쪽돌림|고관절 외회전|Hip external rotation|L|piriformis glutmax|sartorius iliopsoas adductors glutmed hams|hir|6|0|
kne|무릎 폄|슬관절 신전|Knee extension|L|quads|tfl glutmax|kne|0|8|
knf|무릎 굽힘|슬관절 굴곡|Knee flexion|L|hams|gastroc sartorius adductors tfl|knf|0|9|
apf|발목 발바닥쪽 굽힘|족관절 저측굴곡|Ankle plantar flexion|L|gastroc soleus|fiblong|an|6|0|
adf|발목 발등쪽 굽힘|족관절 배측굴곡|Ankle dorsiflexion|L|tibant||an|6|10|
inv|발 안쪽번짐|족부 내번|Foot inversion|L|tibant|gastroc soleus|inv|5|0|발바닥이 안쪽을 보게 돌려요. 주로 만드는 근육: 앞정강근, 뒤정강근
eve|발 가쪽번짐|족부 외번|Foot eversion|L|fiblong||inv|5|9|발바닥이 바깥쪽을 보게 돌려요. 주로 만드는 근육: 긴종아리근, 짧은종아리근
tof|발가락 굽힘|족지 굴곡|Toe flexion|L|||to|6|12|주로 만드는 근육: 긴발가락굽힘근, 긴엄지굽힘근
toe|발가락 폄|족지 신전|Toe extension|L|||to|6|0|주로 만드는 근육: 긴발가락폄근, 긴엄지폄근
trf|몸통 굽힘|체간 굴곡|Trunk flexion|T|rectus oblique|intoblique transabd iliopsoas|tr|3|11|
tre|몸통 폄|체간 신전|Trunk extension|T|erector|ql splenius lats|tr|10|0|
trl|몸통 옆굽힘|체간 측굴|Trunk lateral flexion|T|oblique erector|intoblique transabd ql rectus lats iliopsoas|trl|0|7|
trr|몸통 돌림|체간 회전|Trunk rotation|T|oblique intoblique|erector transabd rectus|trr|0|8|
nef|목 굽힘|경부 굴곡|Neck flexion|H|scm|trap scalenes|ne|6|12|
nee|목 폄|경부 신전|Neck extension|H|splenius trap|erector scm|ne|6|0|
nel|목 옆굽힘|경부 측굴|Neck lateral flexion|H|scalenes scm|splenius trap erector|nel|0|7|
ner|목 돌림|경부 회전|Neck rotation|H|scm splenius|trap scalenes erector|ner|0|9|
jwo|턱 벌리기|하악골 하강|Mandibular depression|H|||jw|0|6|입을 벌리는 움직임이에요. 주로 만드는 근육: 가쪽날개근, 두힘살근
jwc|턱 다물기|하악골 거상|Mandibular elevation|H|masseter temporalis||jw|6|0|'''
def js():
    M=[];H={}
    for l in D.split('\n'):
        i,k,h,e,p,ok,no,s,a,b,inf=l.split('|');m=dict(id='m_'+i,ko=k,h=h,en=e,p=p,ok=ok.split(),s=s,a=int(a),b=int(b))
        if inf:m['info']=inf
        M.append(m);H['m_'+i]=no.split()
    return 'const MOVES='+json.dumps(M,ensure_ascii=False,separators=(',',':'))+';','const HELP='+json.dumps(H,separators=(',',':'))+';',len(M)
