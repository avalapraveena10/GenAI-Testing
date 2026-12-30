class APITest:
    def __init__(self,test_id,endpoint,expected_status,actual_status):
        self.test_id=test_id
        self.endpoint=endpoint
        self.expected_status=expected_status
        self.actual_status=actual_status
    def run(self):
       if self.expected_status==self.actual_status:
            return "PASS"
       else:
           return "FAIL"
    def report(self):
        return self.test_id + "|" + self.endpoint +"|"+self.expected_status + "|" + self.actual_status
    def is_successful(self):
        if self.actual_status >=200 and self.actual_status<=299:
            return True
        else:
            return False
tc1=APITest(101,"/students",200,200)
tc2=APITest(102,"/students/10",200,404)
tc3=APITest(103,"/login",401,401)
tc4=APITest(104,"/register",201,201)

test=[tc1,tc2,tc3,tc4]

for t in test:
    print(t.test_id, "|", t.endpoint,"|", t.run(), "| Successful: ", t.is_successful())