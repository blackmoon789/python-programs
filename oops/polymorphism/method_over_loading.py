class method_over :
    def add(self,datatype,*args) :
        if (datatype == "int") :
            answer = 0
        if (datatype == 'str') :
            answer = ''
        for x in args :
            answer = answer + x
        print(answer)
a=method_over()
a.add('int',5,15)
a.add("str",'computer',' ','science')