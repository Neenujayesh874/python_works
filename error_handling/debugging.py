def expo(base,pow):

    return base**pow

assert expo(2,3)==8,"test case 1 failed with arg 2,3"

assert expo(4,2)==16,"test case 2 failed with arg 4,2"

assert expo(1,5)==1,"test case 3 failed with arg 1,5"

assert expo(3,3)==27,"test case 4 failed with arg 3,3"

assert expo(5,0)==1,"test case 5 failed with arg 5,0"

assert expo(6,1)==6,"test case 6 failed with arg 6,1"

print("ok")