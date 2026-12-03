import importlib.util,sys
spec=importlib.util.spec_from_file_location("s","C35_xi_search.py")
src=open("C35_xi_search.py").read().split("for kind in")[0]; exec(src)
E=edges('or')
for d in [7,8,9]: print("or d=",d,"min residual:",search(E,d,trials=15,seed=d))
print("or d=5 more restarts:",search(E,5,trials=60,seed=11))
