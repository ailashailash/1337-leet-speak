#!/usr/bin/env python3
"""AILASH // 1337 LEET SPEAK - animated offline terminal translator."""
import os, sys, time, random, shutil, subprocess, argparse, secrets, string, math, getpass, re

# ANSI palette
R='\033[0m'; B='\033[1m'; D='\033[2m'; G='\033[92m'; LG='\033[32m'; C='\033[96m'; W='\033[97m'; Y='\033[93m'; RED='\033[91m'; M='\033[95m'
HIDE='\033[?25l'; SHOW='\033[?25h'; CLEAR='\033[2J\033[H'
LEVELS=('classic','advanced','extreme')
MAPS={
'classic': {'A':'4','B':'8','C':'(','D':'|)','E':'3','F':'|=','G':'6','H':'|-|','I':'1','J':'_|','K':'|<','L':'|_','M':'|\\/|','N':'|\\|','O':'0','P':'|*','Q':'0_','R':'12','S':'5','T':'7','U':'|_|','V':'\\/','W':'\\/\\/','X':'><','Y':'¥','Z':'2'},
'advanced': {'A':'@','B':'|3','C':'<','D':'|]','E':'€','F':'ph','G':'9','H':'#','I':'!','J':'_/','K':'|{','L':'£','M':'/\\/\\','N':'/\\/','O':'()','P':'|o','Q':'()_','R':'Я','S':'$','T':'+','U':'(_)','V':'|/','W':'vv','X':'}{','Y':'`/','Z':'7_'},
'extreme': {'A':'Д','B':'ß','C':'©','D':'Ð','E':'[-','F':'ƒ','G':'(_+','H':'}{','I':'!','J':'¿','K':'/|','L':'£','M':'|v|','N':'И','O':'Ø','P':'¶','Q':'0,','R':'®','S':'§','T':'†','U':'µ','V':'√','W':'Ш','X':'×','Y':'Ч','Z':'≥'}
}

def term_size(): return shutil.get_terminal_size((80,24))
def pause(t=.02): time.sleep(t)
def clear(): print(CLEAR, end='')
def center(s): return s.center(max(40,term_size().columns))
def typewrite(s, color=G, delay=.008):
    for ch in s: print(color+ch+R,end='',flush=True); pause(delay)
    print()

def banner():
    w=term_size().columns
    art=[r'   _    ___ _      _    ____  _   _',r'  / \  |_ _| |    / \  / ___|| | | |',r' / _ \  | || |   / _ \ \___ \| |_| |',r'/ ___ \ | || |__/ ___ \ ___) |  _  |',r'/_/   \_\___|____/_/   \_\____/|_| |_|']
    print(G+B)
    for line in art: print(center(line))
    print(C+B+center('1337  L E E T  S P E A K')+R)
    print(D+center('A I L A S H   //   K A L I   L I N U X   T E R M I N A L')+R)
    print(D+center('OFFLINE TEXT CONVERTER  •  HACKER / GAMING EDITION')+R)

def glitch_intro():
    print(HIDE,end='')
    try:
        for frame in range(7):
            clear(); print(G+B+center(random.choice(['[ ACCESSING THE MATRIX ]','[ INITIALIZING 1337 CORE ]','[ LOADING SYMBOL DATABASE ]','[ ESTABLISHING LOCAL SESSION ]']))+R)
            print(C+center(''.join(random.choice('01ABCDEF#$%&') for _ in range(48)))+R)
            pause(.09)
    finally: print(SHOW,end='')

def loading(label='BOOTING AILASH 1337 CORE'):
    print('\n'+C+B+label+R)
    for i in range(31):
        pct=int(i/30*100); bar='█'*i+'░'*(30-i)
        print(f'\r{G}[{bar}]{R} {W}{pct:3d}%{R}',end='',flush=True); pause(.012)
    print('\n')

def matrix_rain(seconds=2.0):
    cols=max(20,min(term_size().columns,100)); rows=max(6,min(term_size().lines-2,26))
    drops=[random.randrange(-rows,0) for _ in range(cols)]; chars='01アイウエオカキクケコ$#@%&*'
    end=time.time()+seconds; print(HIDE,end='')
    try:
        while time.time()<end:
            lines=[]
            for y in range(rows):
                line=[]
                for x in range(cols):
                    if y==drops[x]: line.append(W+random.choice(chars)+R)
                    elif y in (drops[x]-1,drops[x]-2): line.append(G+random.choice(chars)+R)
                    else: line.append(' ')
                lines.append(''.join(line))
            print('\033[H'+'\n'.join(lines),end='',flush=True)
            drops=[d+1 if d<rows+random.randint(1,3) else random.randrange(-rows,0) for d in drops]
            pause(.045)
    finally: print(SHOW+R,end='',flush=True)

def encode(text, level):
    mp=MAPS[level]
    return ''.join(mp.get(ch.upper(),ch) for ch in text)

def decode(text, level):
    # Longest-token-first parsing; case-insensitive for alphabetic tokens.
    reverse=sorted(((v,k) for k,v in MAPS[level].items()),key=lambda x:len(x[0]),reverse=True)
    out=[]; i=0
    while i<len(text):
        hit=None
        for token,letter in reverse:
            if text[i:i+len(token)].casefold()==token.casefold(): hit=(token,letter); break
        if hit: out.append(hit[1]); i+=len(hit[0])
        else: out.append(text[i]); i+=1
    return ''.join(out)

def choose_level(default='classic'):
    print(f'\n{C+B}SELECT ENCRYPTION STYLE{R}')
    for n,name,desc in [(1,'classic','Readable gamer leet'),(2,'advanced','Hacker symbols & substitutions'),(3,'extreme','Heavy Unicode / elite style')]:
        print(f'  {G}[{n}]{R} {W}{name.upper():<10}{R} {D}{desc}{R}')
    while True:
        v=input(f'{Y}ailash@1337 {C}level>{R} ').strip().lower()
        if not v: return default
        if v in ('1','2','3'): return LEVELS[int(v)-1]
        if v in LEVELS: return v
        print(RED+'Choose 1, 2, or 3.'+R)

def copy_text(value):
    for cmd in (['xclip','-selection','clipboard'],['xsel','--clipboard','--input'],['wl-copy']):
        if shutil.which(cmd[0]):
            try: subprocess.run(cmd,input=value.encode(),check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); return True
            except Exception: pass
    return False

def output_panel(result):
    width=max(42,min(term_size().columns-4,90)); inner=width-4
    print(C+'  ╭'+'─'*(width-4)+'╮'+R)
    print(C+'  │ '+G+B+'TRANSLATION OUTPUT'.ljust(inner)+R+C+'│'+R)
    for line in (result[i:i+inner] for i in range(0,len(result),inner)) or ['']:
        print(C+'  │ '+R+W+line.ljust(inner)+R+C+'│'+R)
    print(C+'  ╰'+'─'*(width-4)+'╯'+R)

def translator(mode):
    clear(); banner(); level=choose_level()
    print(f'\n{D}MODE: {mode.upper()}  //  PROFILE: {level.upper()}  //  /back to menu{R}')
    while True:
        try: raw=input(f'\n{G}ailash@1337{R}:{C}~{R}$ ')
        except EOFError: return
        if raw.strip().lower() in ('/back','/exit','quit'): return
        if raw.strip().lower()=='/level': level=choose_level(level); continue
        if raw.strip().lower()=='/help': print(D+'/level change style  |  /back main menu'+R); continue
        result=encode(raw,level) if mode=='encode' else decode(raw,level)
        output_panel(result)
        if result:
            ans=input(f'{Y}[C]{R} Copy output to clipboard? (y/N) ').strip().lower()
            if ans=='y': print((G+'[+] COPIED TO CLIPBOARD'+R) if copy_text(result) else (Y+'[!] Install xclip, xsel, or wl-clipboard for clipboard support.'+R))

def alphabet_reference():
    clear(); banner(); print(f'\n{C+B}A-Z // COMPLETE LEET DATABASE{R}\n')
    print(f'{W}{"LETTER":<9}{"CLASSIC":<14}{"ADVANCED":<15}{"EXTREME":<12}{R}')
    print(G+'─'*53+R)
    for ch in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
        print(f'{G}{ch:<9}{R}{MAPS["classic"][ch]:<14}{MAPS["advanced"][ch]:<15}{MAPS["extreme"][ch]:<12}')
    print(f'\n{C+B}NUMBER / SYMBOL REFERENCE{R}')
    print('  0=O  1=I  2=Z  3=E  4=A  5=S  6=G  7=T  8=B  9=G/Q')
    print(f'\n{D}Leet has no single official alphabet; variants may be ambiguous.{R}')
    input(f'\n{Y}Press ENTER to return...{R}')

def username_generator():
    clear(); banner(); level=choose_level()
    roots=['AILASH','SHADOW','PHOENIX','CYBER','GHOST','MATRIX','NIGHT','VENOM','ROOT','WRAITH','ZERO','NOVA','REAPER','GLITCH','VORTEX','DARKBYTE']
    tags=['X','PRO','YT','OP','404','.exe','_09','77','777','_LK']
    print(f'\n{C+B}GAMER TAG / HACKER ALIAS GENERATOR{R}\n')
    for _ in range(18):
        name=random.choice(roots)+random.choice(tags)
        print(f'  {G}{name:<19}{R} {D}→{R} {W+B}{encode(name,level)}{R}')
    input(f'\n{Y}Press ENTER to return...{R}')


def password_strengthener():
    """Create a strong, locally generated password that incorporates a user word."""
    clear(); banner()
    print(f'\n{C+B}SECURE PASSWORD FORGE // WORD + RANDOM ENTROPY{R}')
    print(f'{D}Your word is obfuscated with leet substitutions and mixed with cryptographic randomness.{R}')
    print(f'{Y}[!] Do not reuse passwords. A familiar word still makes a password more guessable.{R}\n')
    while True:
        seed=input(f'{G}ailash@forge{R} {C}word>{R} ').strip()
        seed=''.join(ch for ch in seed if ch.isalnum())
        if seed: break
        print(RED+'[!] Enter at least one letter or number.'+R)
    while True:
        raw=input(f'{G}ailash@forge{R} {C}length [20]>{R} ').strip()
        try: length=int(raw) if raw else 20
        except ValueError:
            print(RED+'[!] Enter a number from 12 to 128.'+R); continue
        if not 12 <= length <= 128:
            print(RED+'[!] Password length must be between 12 and 128.'+R); continue
        break

    # ASCII-only randomized substitutions keep passwords compatible with most sites.
    substitutions={
        'a':['4','@'], 'e':['3'], 'i':['1','!'], 'o':['0'], 's':['$','5'],
        't':['7','+'], 'b':['8'], 'g':['6','9'], 'l':['1'], 'z':['2'],
    }
    seed_part=''.join(secrets.choice(substitutions.get(ch.lower(), [ch])) for ch in seed)
    required=4  # guarantee upper, lower, digit, and symbol
    minimum=len(seed_part)+required
    if length < minimum:
        print(f'\n{RED}[!] Your word needs at least {minimum} characters to keep the whole word and include all character classes.{R}')
        print(f'{Y}    Re-run and choose length {minimum} or higher (maximum 128).{R}')
        input(f'\n{Y}Press ENTER to return...{R}')
        return

    upper=string.ascii_uppercase
    lower=string.ascii_lowercase
    digits=string.digits
    symbols='!@#$%^&*()-_=+[]{}:,.?'
    # Include a guaranteed character from each class, then fill with CSPRNG choices.
    chars=[secrets.choice(upper),secrets.choice(lower),secrets.choice(digits),secrets.choice(symbols)]
    pool=upper+lower+digits+symbols
    remaining=length-len(seed_part)-len(chars)
    chars.extend(seed_part)
    chars.extend(secrets.choice(pool) for _ in range(remaining))
    # Shuffle with the secrets module so the guaranteed characters aren't predictable.
    for i in range(len(chars)-1,0,-1):
        j=secrets.randbelow(i+1); chars[i],chars[j]=chars[j],chars[i]
    password=''.join(chars)
    random_count=length-len(seed_part)
    print(f'\n{C}╭'+'─'*58+'╮'+R)
    print(f'{C}│{R} {G+B}GENERATED PASSWORD{R}')
    print(f'{C}├'+'─'*58+'┤'+R)
    print(f'{C}│{R} {W+B}{password}{R}')
    print(f'{C}╰'+'─'*58+'╯'+R)
    print(f'\n  {G}[+] LENGTH{R}          : {length} characters')
    print(f'  {G}[+] CHARACTER SETS{R}  : Uppercase / Lowercase / Numbers / Symbols')
    print(f'  {G}[+] WORD COMPONENT{R}  : Included as randomized leet substitutions')
    print(f'  {G}[+] RANDOM COMPONENT{R}: {random_count} characters including guaranteed character classes')
    print(f'  {Y}[!] SECURITY NOTE{R}    : Because it contains your chosen word, it is less secure than a fully random password of equal length.')
    if copy_text(password): print(f'\n{G}[+] Password copied to clipboard.{R}')
    else: print(f'\n{D}Clipboard tools not found. Select and copy the password manually.{R}')
    input(f'\n{Y}Press ENTER to return...{R}')


def premium_panel(title, lines, color=C):
    """Consistent premium bordered terminal panel."""
    width=max(48,min(term_size().columns-4,92))
    inner=width-4
    print(color+'  ╭'+'─'*(width-2)+'╮'+R)
    print(color+'  │ '+W+B+title.center(inner)+R+color+' │'+R)
    print(color+'  ├'+'─'*(width-2)+'┤'+R)
    for item in lines:
        chunks=[item[i:i+inner] for i in range(0,len(item),inner)] or ['']
        for chunk in chunks:
            print(color+'  │ '+R+chunk.ljust(inner)+color+' │'+R)
    print(color+'  ╰'+'─'*(width-2)+'╯'+R)


def password_strength(password):
    """Offline heuristic checker; never sends or saves the supplied password."""
    if not password:
        return 0, 'EMPTY', ['Enter a password to analyze.'], 0.0
    lower=password.lower()
    classes=sum(bool(re.search(pattern,password)) for pattern in
                (r'[a-z]',r'[A-Z]',r'\d',r'[^A-Za-z0-9]'))
    pool=sum(size for size,pat in [(26,r'[a-z]'),(26,r'[A-Z]'),(10,r'\d'),(33,r'[^A-Za-z0-9]')] if re.search(pat,password))
    entropy=len(password)*math.log2(max(pool,1))
    score=0; tips=[]
    n=len(password)
    if n>=16: score+=2
    elif n>=12: score+=1
    else: tips.append('Use at least 16 characters; 20–24+ is better.')
    if n>=24: score+=1
    if classes>=4: score+=2
    elif classes>=3: score+=1
    else: tips.append('Mix uppercase, lowercase, digits and symbols.')
    if len(set(password))>=min(10,n): score+=1
    else: tips.append('Avoid repeated characters and predictable patterns.')
    if not re.search(r'(.)\1{2,}',password): score+=1
    else: tips.append('Avoid repeating the same character 3+ times.')
    if not re.search(r'(0123|1234|2345|3456|4567|5678|6789|abcd|qwer|asdf|zxcv)',lower): score+=1
    else: tips.append('Avoid keyboard or sequential patterns.')
    common={'password','password123','123456789','qwerty123','letmein','admin','welcome','iloveyou','monkey','dragon'}
    if lower in common or any(w in lower for w in common):
        score-=3; tips.append('Contains a very common password or phrase.')
    personal={'ailash','ailas','admin','user','kali','hacker','password'}
    if any(w in lower for w in personal):
        score-=1; tips.append('Avoid names, usernames and familiar personal words.')
    score=max(0,min(8,score))
    if score<=2: label='VERY WEAK'
    elif score<=4: label='WEAK'
    elif score<=5: label='FAIR'
    elif score<=6: label='STRONG'
    else: label='VERY STRONG'
    if not tips: tips.append('Good mix. Use a unique password and enable MFA where available.')
    return score,label,tips,entropy


def strength_checker():
    clear(); banner()
    premium_panel('PASSWORD SECURITY LAB // OFFLINE CHECKER',[
        G+'[ PRIVACY ]'+R+' Password is analyzed locally only; it is not saved or transmitted.',
        Y+'[ NOTE ]'+R+' This is a heuristic check, not a breach-database lookup or guarantee.',
        'Tip: use a password manager and enable multi-factor authentication.'
    ])
    while True:
        try: password=getpass.getpass(f'\n{G}ailash@security{R} {C}password (hidden)>{R} ')
        except (EOFError,KeyboardInterrupt): return
        if password.strip().lower() in ('/back','/exit'): return
        if not password:
            print(RED+'[!] Password cannot be empty.'+R); continue
        score,label,tips,entropy=password_strength(password)
        filled=round(score/8*24); bar='█'*filled+'░'*(24-filled)
        col=RED if score<=2 else Y if score<=4 else C if score<=5 else G
        premium_panel('SECURITY ANALYSIS',[
            f'RATING       : {col}{B}{label}{R}',
            f'SCORE        : {score}/8',
            f'STRENGTH     : {col}[{bar}]{R}',
            f'LENGTH       : {len(password)} characters',
            f'CHAR SETS    : {sum(bool(re.search(p,password)) for p in (r"[a-z]",r"[A-Z]",r"\d",r"[^A-Za-z0-9]"))}/4',
            f'EST. ENTROPY : {entropy:.1f} bits (rough estimate only)',
        ], col)
        print(f'\n{Y}{B}RECOMMENDATIONS{R}')
        for tip in tips: print(f'  {G}›{R} {tip}')
        print(f'\n{D}Enter another password, or type /back to return to menu.{R}')


def stats():
    clear(); banner(); print(f'\n{C+B}SYSTEM / ENGINE INFO{R}')
    print(f'  {G}ENGINE{R}       : AILASH 1337 LEET SPEAK')
    print(f'  {G}VERSION{R}      : 4.0 PREMIUM SECURITY EDITION')
    print(f'  {G}PYTHON{R}       : {sys.version.split()[0]}')
    print(f'  {G}PLATFORM{R}     : {sys.platform}')
    print(f'  {G}ENCODING{R}     : OFFLINE / LOCAL')
    print(f'  {G}PROFILES{R}     : CLASSIC / ADVANCED / EXTREME')
    print(f'  {G}SECURITY{R}     : SECRETS-BASED GENERATOR / OFFLINE STRENGTH CHECKER')
    print(f'  {G}DEPENDENCIES{R} : PYTHON STANDARD LIBRARY')
    input(f'\n{Y}Press ENTER to return...{R}')

def menu():
    while True:
        clear(); banner()
        print(f'\n{G}  [01]{R} {W}ENGLISH       {C}→{R} {W}1337 LEET SPEAK{R}')
        print(f'{G}  [02]{R} {W}1337 LEET SPEAK {C}→{R} {W}ENGLISH{R}')
        print(f'{G}  [03]{R} {W}FULL ALPHABET DATABASE (A-Z / 0-9){R}')
        print(f'{G}  [04]{R} {W}GAMER TAG / HACKER ALIAS GENERATOR{R}')
        print(f'{G}  [05]{R} {W}MATRIX RAIN ANIMATION{R}')
        print(f'{G}  [06]{R} {W}ENGINE / SYSTEM INFO{R}')
        print(f'{G}  [07]{R} {W}SECURE PASSWORD FORGE (WORD + RANDOM PASSWORD){R}')
        print(f'{G}  [08]{R} {W}PASSWORD STRENGTH CHECKER (HIDDEN INPUT / OFFLINE){R}')
        print(f'{RED}  [00]{R} {W}EXIT SESSION{R}')
        try: choice=input(f'\n{Y}ailash@kali{R}:{C}~/1337{R}$ ').strip().lower()
        except EOFError: break
        if choice in ('1','01','e','encode'): translator('encode')
        elif choice in ('2','02','d','decode'): translator('decode')
        elif choice in ('3','03','a','alphabet'): alphabet_reference()
        elif choice in ('4','04','g','generator'): username_generator()
        elif choice in ('5','05','m','matrix'):
            clear(); matrix_rain(4.0); input(f'\n{Y}Press ENTER to return...{R}')
        elif choice in ('6','06','i','info'): stats()
        elif choice in ('7','07','p','password','forge'): password_strengthener()
        elif choice in ('8','08','s','strength','checker'): strength_checker()
        elif choice in ('0','00','q','exit'): print(G+'[+] SESSION CLOSED // STAY 1337, AILASH!'+R); break
        else: print(RED+'[!] Invalid command.'+R); pause(.7)

def main():
    parser=argparse.ArgumentParser(description='AILASH 1337 LEET SPEAK terminal tool')
    parser.add_argument('--no-animation',action='store_true',help='skip startup animation')
    parser.add_argument('--encode',metavar='TEXT',help='encode text using classic leet')
    parser.add_argument('--decode',metavar='TEXT',help='decode classic leet text')
    parser.add_argument('--level',choices=LEVELS,default='classic',help='encoding level for one-shot mode')
    parser.add_argument('--password',metavar='WORD',help='generate a password containing an obfuscated version of WORD')
    parser.add_argument('--length',type=int,default=20,help='password length for --password (12-128, default: 20)')
    args=parser.parse_args()
    if args.encode is not None: print(encode(args.encode,args.level)); return
    if args.decode is not None: print(decode(args.decode,args.level)); return
    if args.password is not None:
        seed=''.join(ch for ch in args.password if ch.isalnum())
        if not seed: parser.error('--password needs at least one alphanumeric character')
        if not 12 <= args.length <= 128: parser.error('--length must be between 12 and 128')
        substitutions={'a':['4','@'],'e':['3'],'i':['1','!'],'o':['0'],'s':['$','5'],'t':['7','+'],'b':['8'],'g':['6','9'],'l':['1'],'z':['2']}
        seed_part=''.join(secrets.choice(substitutions.get(ch.lower(),[ch])) for ch in seed)
        if args.length < len(seed_part)+4: parser.error(f'--length must be at least {len(seed_part)+4} to include the whole word and all character classes')
        pools=[string.ascii_uppercase,string.ascii_lowercase,string.digits,'!@#$%^&*()-_=+[]{}:,.?']
        chars=[secrets.choice(pool) for pool in pools]
        pool=''.join(pools); chars.extend(seed_part); chars.extend(secrets.choice(pool) for _ in range(args.length-len(chars)))
        for i in range(len(chars)-1,0,-1):
            j=secrets.randbelow(i+1); chars[i],chars[j]=chars[j],chars[i]
        print(''.join(chars)); return
    if not sys.stdin.isatty() or not sys.stdout.isatty(): print('Run this program in an interactive terminal.'); return
    try:
        if not args.no_animation: glitch_intro(); loading()
        menu()
    except KeyboardInterrupt: print('\n'+Y+'[!] CTRL+C // SESSION INTERRUPTED SAFELY'+R)
    finally: print(SHOW+R,end='',flush=True)

if __name__=='__main__': main()
