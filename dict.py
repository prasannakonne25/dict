Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a = {"name":"prasanna","year":2026,"month":"june"}
print(a)
{'name': 'prasanna', 'year': 2026, 'month': 'june'}
type(a)
<class 'dict'>
a.values()
dict_values(['prasanna', 2026, 'june'])
a.keys()
dict_keys(['name', 'year', 'month'])
a.items()
dict_items([('name', 'prasanna'), ('year', 2026), ('month', 'june')])
#update
a ={"city":"vij","country":"india"}
a.update()
a
{'city': 'vij', 'country': 'india'}
a.update({"state":"ap"},{"name":"prasanna"})
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    a.update({"state":"ap"},{"name":"prasanna"})
TypeError: update expected at most 1 argument, got 2
a.update({"state":"ap","name":"prasanna"})
a
{'city': 'vij', 'country': 'india', 'state': 'ap', 'name': 'prasanna'}
#setdefault
a ={"day":"thursday","date":4}
a.setdefault({"time",10})
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    a.setdefault({"time",10})
TypeError: cannot use 'set' as a dict key (unhashable type: 'set')
a.setdefault("time",10)
10
a ={"name":"prasanna","mailid":"prasannakonne25@gamil.com"}
a.get("name")
'prasanna'
a["name"]
'prasanna'
a["prasanna"]
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    a["prasanna"]
KeyError: 'prasanna'
>>> a.get("prasanna")
>>> a
{'name': 'prasanna', 'mailid': 'prasannakonne25@gamil.com'}
>>> a = {"city":"vij","mailid":"prasannakonne25@gmail.com","mobileno":8297676859}
>>> a.pop("city")
'vij'
>>> a.popitem()
('mobileno', 8297676859)
>>> a
{'mailid': 'prasannakonne25@gmail.com'}
>>> #copy
>>> a={"date":4,"month":6,"year":2026}
>>> a.copy()
{'date': 4, 'month': 6, 'year': 2026}
>>> a.clear()
>>> a
{}
>>> a={"date":4,"month":6,"year":2026}
>>> len(a)
3
>>> 
>>> a ={"name":"prasanna","city":"vij","name":"prasanna"}
>>> print(a)
{'name': 'prasanna', 'city': 'vij'}
>>> a ={"name":"prasanna","city":"vij","name":"lakshmi"}
>>> print(a)
{'name': 'lakshmi', 'city': 'vij'}
>>> a ={"name":"prasanna","city":"vij","name1":"lakshmi"}
>>> print(a)
{'name': 'prasanna', 'city': 'vij', 'name1': 'lakshmi'}
>>> #keys
>>> a ={"idnos":[10,21,25],"name":["prasanna","lakshmi","vishalakshi"]}
>>> print(a)
{'idnos': [10, 21, 25], 'name': ['prasanna', 'lakshmi', 'vishalakshi']}
>>> a.keys()
dict_keys(['idnos', 'name'])
>>> a.values()
dict_values([[10, 21, 25], ['prasanna', 'lakshmi', 'vishalakshi']])
>>> a.items()
dict_items([('idnos', [10, 21, 25]), ('name', ['prasanna', 'lakshmi', 'vishalakshi'])])
