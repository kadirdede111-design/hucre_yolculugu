FPS=24;D=0.7
import os
U=os.path.join(os.path.dirname(os.path.abspath(__file__)),'klipler','')
# file, slot, speech lead, audio in, audio out, [(t,clip t)...], ambience gain
S=[('sahne1',7.3,.9,0,6.3,[(0,0),(8,7.95)],.35),
('sahne2',7.0,.8,6.7,12.3,[(0,0),(7.7,7.7)],0),
('sahne3',7.2,.7,12.6,17.75,[(0,0),(7.9,7.9)],.45),
('sahne4',11.0,.7,17.8,27.85,[(0,0),(4.4,3.4),(7.5,5.1),(11.7,7.95)],0),
('sahne5',9.9,.7,27.9,37.1,[(0,0),(10.6,7.95)],.3),
('sahne6',9.9,.6,37.2,46.55,[(0,0),(5.6,4.9),(10.6,7.95)],0),
('sahne7',9.3,.8,46.65,54.95,[(0,0),(10,7.95)],0),
('sahne8',9.8,.7,55.1,64.15,[(0,0),(5.9,5.0),(10.5,7.95)],.4),
('sahne9',9.6,.8,64.25,70.82,[(0,0),(9.6,7.95)],0)]
ON=[0,6.88,12.81,18.09,28.15,37.48,46.93,55.38,64.54]
T=[0]
for s in S:T.append(T[-1]+s[1])
END=T[-1]
def at(a): # narration time -> video time
    i=max(k for k in range(9) if a>=ON[k]-.3); return T[i]+S[i][2]+a-ON[i]
C=[(0,2.7,'Gece on bir. Herkes uyuyor…'),(3.4,5.75,'Ama bu camın altında bir şey yaşıyor.'),(6.88,9.64,'Bu duvarı tuğlalar oluşturur. Peki ya seni?'),(10.27,11.92,'Trilyonlarca hücre!'),(12.81,15.32,'İçeri girmenin tek yolu var: küçülmek.'),(15.83,17.46,'Tutun… iniyoruz!'),(18.09,21.03,'Karşımızda dev bir engel: hücre duvarı.'),(21.84,25.06,'Geçtik! Ama dur! Bir de hücre zarı var.'),(25.71,27.6,'Neyin gireceğine o karar verir.'),(28.15,30.7,'Jöle gibi bir sıvıdayız: sitoplazma.'),(31.57,33.75,'Ve karanlığın içinden… o çıkıyor.'),(34.37,36.8,'Çekirdek! Burayı yöneten o.'),(37.48,41.25,'Şu dev keseye bak! Koful, hücrenin su deposu.'),(41.95,42.9,'Ya bu yeşiller?'),(43.45,46.25,'Kloroplastlar! Işıkla besin üretiyorlar.'),(46.93,48.45,'Şşş… Duyuyor musun?'),(48.9,53.05,'Mitokondri. Hiç durmadan enerji üretiyor. O durursa…'),(53.53,54.6,'…her şey durur.'),(55.38,59.95,'Burası farklı. Duvar yok… Yeşil yok… Bir hayvan hücresindeyiz!'),(60.64,63.85,'Şu sarı yapı sentrozom, hücre bölünürken görev alır.'),(64.54,66.9,'Bir dakika… Zar kapanıyor. Çıkış yok!'),(67.64,69.6,'Buradan ancak hücreyi tanıyan çıkabilir.'),(70.2,70.82,'Hazır mısın?')]
L=[(20.35,21.9,'Hücre duvarı',(120,200,90)),(23.8,27.6,'Hücre zarı',(240,150,190)),(29.7,31.3,'Sitoplazma',(170,160,230)),(34.37,36.8,'Çekirdek',(185,140,255)),(39.0,41.6,'Koful',(110,190,255)),(43.45,46.2,'Kloroplast',(130,220,90)),(48.9,53.0,'Mitokondri',(255,150,70)),(58.3,60.3,'Hayvan hücresi',(240,150,190)),(60.64,63.9,'Sentrozom',(255,210,60))]
