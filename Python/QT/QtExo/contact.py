class Contact:
    
    def __init__(self, _first_name, _last_name, _age, _mail):
        self._first_name = _first_name
        self._last_name = _last_name
        self._age = _age
        self._mail = _mail

    def __str__(self):
        return f"contact : \n First Name : {self._first_name} \n Last Name : {self._last_name} \n Mail : {self._mail}" \
        f"\n Age : {self._age}"