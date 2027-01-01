import sys
from pathlib import Path

def audit(text):
    errors=[]; seen=set(); event=None
    # Keep the first physical line number for diagnostics after unfolding.
    lines = []
    for number, line in enumerate(text.splitlines(), 1):
        if lines and line.startswith((' ', '\t')):
            lines[-1][1] += line[1:]
        else:
            lines.append([number, line])
    for number, line in lines:
        if line=='BEGIN:VEVENT': event={'line':number}; continue
        if line=='END:VEVENT' and event is not None:
            if 'DTSTART' not in event: errors.append(f"{event['line']}: missing DTSTART")
            uid=event.get('UID')
            if uid in seen: errors.append(f"{event['line']}: duplicate UID {uid}")
            if uid: seen.add(uid)
            if event.get('DTEND','') and event.get('DTSTART','') and event['DTEND'] <= event['DTSTART']: errors.append(f"{event['line']}: DTEND <= DTSTART")
            event=None; continue
        if event is not None and ':' in line:
            key,value=line.split(':',1); event[key.split(';')[0]]=value
    if 'BEGIN:VCALENDAR' not in text or 'END:VCALENDAR' not in text: errors.append('missing VCALENDAR boundary')
    return errors

if __name__=='__main__':
    if len(sys.argv)!=2: print('Usage: python3 main.py calendar.ics'); raise SystemExit(2)
    try: errors=audit(Path(sys.argv[1]).read_text(encoding='utf-8-sig'))
    except OSError as exc: print(exc); raise SystemExit(2)
    print('\n'.join(errors) if errors else 'Calendar structure looks consistent.')
    raise SystemExit(bool(errors))
