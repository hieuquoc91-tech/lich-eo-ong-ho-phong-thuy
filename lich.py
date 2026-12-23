# Sinh schedule.json: python3 lich.py. Mệnh: nam Tân Mùi 1991, Lộ Bàng Thổ, cung Ly (Hỏa)
import json
from math import floor, sin, pi
from datetime import date, timedelta
from collections import Counter
C='Giáp Ất Bính Đinh Mậu Kỷ Canh Tân Nhâm Quý'.split()
Z='Tý Sửu Dần Mão Thìn Tỵ Ngọ Mùi Thân Dậu Tuất Hợi'.split()
NA='Hải Trung Kim,Lư Trung Hỏa,Đại Lâm Mộc,Lộ Bàng Thổ,Kiếm Phong Kim,Sơn Đầu Hỏa,Giản Hạ Thủy,Thành Đầu Thổ,Bạch Lạp Kim,Dương Liễu Mộc,Tuyền Trung Thủy,Ốc Thượng Thổ,Tích Lịch Hỏa,Tùng Bách Mộc,Trường Lưu Thủy,Sa Trung Kim,Sơn Hạ Hỏa,Bình Địa Mộc,Bích Thượng Thổ,Kim Bạch Kim,Phú Đăng Hỏa,Thiên Hà Thủy,Đại Trạch Thổ,Thoa Xuyến Kim,Tang Đố Mộc,Đại Khê Thủy,Sa Trung Thổ,Thiên Thượng Hỏa,Thạch Lựu Mộc,Đại Hải Thủy'.split(',')
# id: tên, hành chính, hành phụ, đặc điểm
W={
'sq-vang':('Seiko Quartz SQ mặt vàng','Thổ','Thổ','vỏ vàng, mặt vàng, dây nâu đậm'),
'lama':('Seiko số La Mã','Thổ','Kim','vỏ vàng, mặt trắng ngà, dây nâu'),
'dolce-den':('Seiko Dolce vuông vàng, mặt đen','Thổ','Thủy','vỏ vàng, mặt đen'),
'seiko-den-vang':('Seiko vỏ vàng, mặt đen vân dệt','Thổ','Thủy','vỏ vàng, mặt đen'),
'lordmarvel':('Seiko Lord Marvel','Kim','Thổ','mặt bạc, vỏ và cọc số vàng'),
'kq-kem':('Seiko King Quartz mặt kem','Kim','Thổ','vỏ thép, mặt kem, kim vàng'),
'kq-trang':('Seiko King Quartz mặt trắng','Kim','Thổ','vỏ thép, mặt trắng, kim vàng'),
'gq-9943':('Seiko Grand Quartz dây da cam','Kim','Hỏa','vỏ thép, mặt bạc, dây cam'),
'gq-bac':('Seiko Grand Quartz dây đen','Kim','Thủy','vỏ thép, mặt bạc, dây đen'),
'dolce-bac':('Seiko Dolce mặt bạc','Kim','Thủy','vỏ thép, mặt bạc, dây đen'),
'edifice':('Casio Edifice Chronograph','Kim','Thủy','vỏ thép, mặt bạc, dây đen'),
'citizen':('Citizen Chronograph','Kim','Thủy','vỏ và dây thép, mặt trắng đen'),
'prospex-den':('Seiko Prospex Diver viền đen','Thủy','Kim','mặt tối, viền đen, dây thép'),
'prospex-xanh':('Seiko Prospex Diver viền thép','Thủy','Kim','mặt xanh đậm, viền và dây thép'),
'carrera':('TAG Heuer Carrera','Thủy','Kim','mặt đen, vỏ và dây thép'),
'seiko5':('Seiko 5 Sports','Thủy','Mộc','mặt đen, dây xanh rêu'),
'connected':('TAG Heuer Connected','Thủy','Hỏa','đen, đổi được mặt số sang đỏ hoặc cam'),
}
FIT={'Hỏa':dict(Thổ=3,Hỏa=2,Kim=1,Mộc=0,Thủy=-2),'Thổ':dict(Thổ=3,Kim=2.5,Hỏa=2,Thủy=.5,Mộc=-1),
'Kim':dict(Thổ=3,Hỏa=1.5,Kim=1.5,Thủy=0,Mộc=-1),'Thủy':dict(Kim=3,Thủy=2,Thổ=2,Hỏa=0,Mộc=0),
'Mộc':dict(Hỏa=3.5,Kim=2.5,Thổ=1,Thủy=-1.5,Mộc=-2)}
DAY={'Hỏa':'Ngày Hỏa sinh cho mệnh Thổ của bạn','Thổ':'Ngày Thổ cùng hành với mệnh bạn',
'Kim':'Ngày Kim làm mệnh Thổ hao khí','Thủy':'Ngày Thủy là ngày tài của mệnh Thổ','Mộc':'Ngày Mộc khắc mệnh Thổ'}
WHY={('Hỏa','Thổ'):'màu vàng nâu đón trọn khí tương sinh',('Hỏa','Kim'):'sắc kim loại giữ khí cân bằng',
('Thổ','Thổ'):'màu vàng nâu tăng thêm sức cho bản mệnh',('Thổ','Kim'):'Thổ đang vượng, sinh Kim để lưu thông',
('Kim','Thổ'):'màu vàng nâu bù lại phần hao',('Kim','Kim'):'sắc kim loại thuận với khí ngày',
('Thủy','Kim'):'Kim bắc cầu Thổ, Kim, Thủy cho khí thông suốt',('Thủy','Thủy'):'màu đen, xanh đậm hợp để cầu tài',('Thủy','Thổ'):'màu vàng nâu giúp giữ vững tài khí',
('Mộc','Kim'):'Kim chế bớt Mộc để bảo vệ bản mệnh',('Mộc','Thổ'):'màu vàng nâu củng cố bản mệnh'}
def newmoon(k):
    T=k/1236.85;r=pi/180;T2=T*T;T3=T2*T
    j=2415020.75933+29.53058868*k+.0001178*T2-.000000155*T3+.00033*sin((166.56+132.87*T-.009173*T2)*r)
    M=359.2242+29.10535608*k-.0000333*T2-.00000347*T3
    m=306.0253+385.81691806*k+.0107306*T2+.00001236*T3
    F=21.2964+390.67050646*k-.0016528*T2-.00000239*T3
    c=(.1734-.000393*T)*sin(M*r)+.0021*sin(2*r*M)-.4068*sin(m*r)+.0161*sin(2*r*m)-.0004*sin(3*r*m)+.0104*sin(2*r*F)-.0051*sin(r*(M+m))-.0074*sin(r*(M-m))+.0004*sin(r*(2*F+M))-.0004*sin(r*(2*F-M))-.0006*sin(r*(2*F+m))+.001*sin(r*(2*F-m))+.0005*sin(r*(2*m+M))
    dt=-.000278+.000265*T+.000262*T2
    return floor(j+c-dt+.5+7/24)
def sun(jd):
    T=(jd-.5-7/24-2451545)/36525;r=pi/180
    M=357.5291+35999.0503*T-.0001559*T*T;L=280.46645+36000.76983*T+.0003032*T*T
    L+=(1.9146-.004817*T)*sin(r*M)+(.019993-.000101*T)*sin(2*r*M)+.00029*sin(3*r*M)
    return int((L%360)/30)
def m11(y):
    k=int((date(y,12,31).toordinal()+1721425-2415021)/29.530588853);n=newmoon(k)
    return newmoon(k-1) if sun(n)>=9 else n
def lunar(d):
    j=d.toordinal()+1721425;k=int((j-2415021.076998695)/29.530588853);s=newmoon(k+1)
    if s>j:s=newmoon(k)
    a=m11(d.year);b=a
    if a>=s:y=d.year;a=m11(y-1)
    else:y=d.year+1;b=m11(y)
    diff=int((s-a)/29);m=diff+11;leap=False
    if b-a>365:
        k0=int((a-2415021.076998695)/29.530588853+.5);i=1;last=sun(newmoon(k0+1))
        while True:
            i+=1;arc=sun(newmoon(k0+i))
            if arc==last or i>=14:break
            last=arc
        off=i-1
        if diff>=off:m=diff+10;leap=diff==off
    if m>12:m-=12
    if m>=11 and diff<4:y-=1
    return j-s+1,m,y,leap
if __name__=='__main__':
    assert lunar(date(2026,2,17))[:3]==(1,1,2026) and lunar(date(2027,2,6))[:3]==(1,1,2027) and lunar(date(2028,1,26))[:3]==(1,1,2028) and lunar(date(2025,1,29))[:3]==(1,1,2025),(lunar(date(2027,2,6)),lunar(date(2028,1,26)))
    assert lunar(date(2025,7,25))==(1,6,2025,True)
    last={w:-20 for w in W};out=[];d=date(2026,12,24);i=0
    while d<=date(2028,12,31):
        n=(d.toordinal()-date(2000,1,1).toordinal()+54)%60;z=n%12;na=NA[n//2];D=na.split()[-1];ld,lm,ly,lp=lunar(d)
        bad={1:'xung',0:'hại',10:'hình, phá'}.get(z);good={6:'lục hợp',3:'tam hợp',11:'tam hợp'}.get(z)
        def sc(w):
            _,a,b,_=W[w];s=.65*FIT[D][a]+.35*FIT[D][b]
            if bad:s+=1.2 if a=='Thổ' or b=='Hỏa' and a!='Thủy' else -1.5 if a=='Thủy' else 0
            if good and a=='Thủy':s+=1.5
            g=i-last[w]
            return s+.13*min(g,32)-(99 if g<7 else 0)
        w=max(W,key=sc);last[w]=i;_,a,b,_=W[w]
        if D=='Mộc' and b=='Hỏa':why='sắc cam đỏ hóa giải: Mộc sinh Hỏa, Hỏa lại sinh Thổ'
        elif a=='Thủy' and D!='Thủy':why='màu tối không phải màu bản mệnh, '+('nhưng chi ngày hợp tuổi nên đeo được' if good else 'chỉ ở mức trung bình, đeo để luân phiên')
        else:why=WHY[D,a]
        hd=(z-(lm-1)%6*2)%12 in(0,1,4,5,7,10)
        out.append(dict(d=d.isoformat(),w=w,cc=C[n%10]+' '+Z[z],na=na,al=f'{ld}/{lm}'+(' nhuận' if lp else ''),hd=hd,
          t=f'{Z[z]} {good or bad} Mùi' if good or bad else '',q=1 if good else -1 if bad else 0,why=f'{DAY[D]}; {why}.'))
        d+=timedelta(1);i+=1
    json.dump(dict(watches={k:dict(ten=v[0],hanh=v[1],phu=v[2],mota=v[3]) for k,v in W.items()},days=out),open('schedule.json','w'),ensure_ascii=False,separators=(',',':'))
    print(Counter(x['w'] for x in out));print('trung bình:',sum('trung bình' in x['why'] for x in out))
    for m in('2027-01','2027-02','2027-08','2028-02'):print(m,len({x['w'] for x in out if x['d'][:7]==m}))
    for x in out[:39]:print(x['d'],x['al'],x['cc'],x['na'],'HĐ' if x['hd'] else '--',x['t'],'|',x['w'],'|',x['why'])
