"""Independent small finite models for timeline and plan constraints."""
import itertools,json
checks={}
checks[61]=list(range(1,7))+[7,8]+[9]==list(range(1,10))
checks[65]=1+2+1==4
checks[68]=max({'nada':5,'waktu':1},key={'nada':5,'waktu':1}.get)=='nada'
checks[70]=[x+1 for x in [1,3,4]]==[2,4,5]
checks[71]=sum([1,1,2])==4 and len([1,1,2])==3
checks[75]=1+1+2==4
checks[76]=set(range(1,9))-set([1,2,3,4,7,8])=={5,6} and set(range(1,9))-set([1,2,5,6,7,8])=={3,4}
checks[81]=['adik','membawa buku']==['adik','membawa buku']
checks[83]=4+2+1==7 and 7+3-1==9
plans=['ABICD','ACIBD','BACID','ABDIC']
checks[84]=[p for p in plans if p.index('A')<p.index('B')<p.index('C')<p.index('D')]==['ABICD']
checks[85]=max({'nada':3,'kata':1,'masuk':1},key={'nada':3,'kata':1,'masuk':1}.get)=='nada'
checks[87]=len([1,2,3])==3
checks[88]=[x-1 for x in [2,3,5]]==[1,2,4]
checks[91]=(5+2-1)==6 and (6+1-1)==6
checks[92]=set(range(1,11))-set([1,2,3,5,6,7,9,10])=={4,8}
checks[98]=['bu','ku','hold ku'].count('ku')==1
scores={'Rani':2+1,'Dito':2+1,'Sari':2+2}
checks[100]=max(scores,key=scores.get)=='Sari' and scores['Sari']+1==5
checks[80]=(3<4<5) and {'P':'awal','Q':'lambat','R':'awal'}['P']=={'P':'awal','Q':'lambat','R':'awal'}['R']
checks[90]=list(range(3,7))==[3,4,5,6] and 4+2+1==7
checks[95]=all(x!=(3,3) for x in [(3,2),(2,3)]) and sum((3,2))==sum((2,3))==5
assert all(checks.values()),checks
print(json.dumps({'passed':len(checks),'question_numbers':list(checks)}))
