class Time:
    def __init__(self,hr,min,sec):
        self.hr = hr
        self.min = min
        self.sec = sec
    # def __add__(self,other):
    #     thr=self.hr+other.hr
    #     tmin=self.min+other.min
    #     tsec=self.sec+other.sec
    #     t = Time(thr,tmin,tsec)
    #     return t

    def __add__(self,other):
        tsec = self.sec + other.sec
        cmin = tsec // 60
        tsec = tsec % 60
        tmin = self.min+other.min+cmin
        chr = tmin // 60
        tmin = tmin % 60
        thr = self.hr +other.hr+chr
        return Time(thr,tmin,tsec)

    
    def __str__(self):
        return f"{self.hr}:{self.min}:{self.sec}"

t1 = Time(12,45,56)
t2 = Time(4,55,36)

t3 = t1 + t2
print(t3)