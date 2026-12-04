"""Owned charts of explicitly fictional exercise data, not edited images."""
from core import HERE
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=HERE/'images';p.mkdir(exist_ok=True)
plt.rcParams.update({'font.size':15,'figure.facecolor':'white'})
fig,ax=plt.subplots(figsize=(9,5),layout='constrained')
bars=ax.bar(['Desa P','Desa Q'],[300,500],color=['#2563eb','#059669'],width=.5)
ax.bar_label(bars,padding=5);ax.set_ylim(0,600);ax.set_ylabel('Penduduk per km²');ax.set_title('Kepadatan rata-rata — data latihan')
ax.spines[['top','right']].set_visible(False);fig.savefig(p/'kepadatan.png',dpi=140);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,5),layout='constrained')
xs=[0,1];w=.32
b1=ax.bar([x-w/2 for x in xs],[12,14],width=w,label='Lokasi A',color='#2563eb')
b2=ax.bar([x+w/2 for x in xs],[8,16],width=w,label='Lokasi B',color='#f59e0b')
ax.bar_label(b1,padding=4);ax.bar_label(b2,padding=4);ax.axhline(15,color='#dc2626',ls='--',label='Batas 15 menit');ax.set_xticks(xs,['Dari P','Dari Q']);ax.set_ylim(0,20);ax.set_ylabel('Waktu jalan (menit)');ax.set_title('Akses ke lokasi pasar — simulasi');ax.legend(loc='upper left',fontsize=11);ax.spines[['top','right']].set_visible(False)
fig.savefig(p/'akses-pasar.png',dpi=140);plt.close(fig)
print('Generated two data charts')
