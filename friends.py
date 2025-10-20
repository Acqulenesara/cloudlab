from pyspark import SparkContext

sc=SparkContext(master="local",appName="averageFriendsApp")
idagenum=sc.textFile("friends.txt")
agenum=idagenum.map(lambda line:line.split(",")).map(lambda x:(int(x[1]),(int(x[2]),1)))
print(agenum.collect())
eachagegrp=agenum.reduceByKey(lambda a,b:(a[0]+b[0],a[1]+b[1]))
print(eachagegrp.collect())
avgnum=eachagegrp.map(lambda a:(a[0],a[1][0]/a[1][1]))
for age,avg in avgnum.collect():
    print(f"{age}: {avg}")
sc.stop()




