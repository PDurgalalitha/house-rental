import re
from constants import indian_state_codes
def isValidMobile(mobile):
      return  {"msg": "Mobile number should have 10 digits", "status":False} if len(mobile) != 10  else {"status": True}

def isValidUserName(existing, new):
      if len(new) < 3:
        return {"msg": "Username should have atleast 3 characters", "status": False} 
      l = list(filter(lambda x: x==new, existing))
      return  {"msg": "username already Exist. Please use another username", "status":False} if len(l) !=0  else {"status": True}

def isValidFullName(name):
      return  {"msg": "Full name should have atleast 5 characters", "status":False} if len(name) < 5  else {"status": True}

def isValidEmail(email):
      pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
      
      return {"status": True} if bool(re.match(pattern, email)) else {"msg": "Invalid Email", "status": False}

def isValidPassword(password):
     return {"status": True} if len(password)>=8 and re.search(r"[^a-zA-Z0-9]", password) else {"msg": "Password should be atleast 8 characters with atleast 1 special symbol", "status": False}


def isValidDoorNo(doorNo):
    pattern= r"^[A-Za-z0-9]+(?:[\-\/][A-Za-z0-9]+)*$"
    return {"status": True} if bool(re.match(pattern, doorNo)) else {"msg": "Invalid Door number", "status": False}

def isNotEmpty(s, name):
     return {"status": True} if len(s.strip())>=3 else {"status": False, "msg": f"{name} should contain atleat one 3 characters"}

def isValidPinCode(pin):
     pattern=r"^[1-9][0-9]{5}$"
     return {"status": True} if bool(re.match(pattern, pin)) else {"msg": "Invalid Pin code", "status": False}

def isValidState(state):
    return {"status": True} if state.upper() in indian_state_codes else {"msg": "Invalid state code", "status":False}

def isGreaterthanZero(num, name):
     return {"status": True} if  num>0 else {"status": False, "msg": f"{name} should be greater than zero"}
     