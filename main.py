#### Fonctions secondaires


# imports

from plotly.graph_objects import Scatter, Figure

### NE PAS MODIFIER ###
def syr_plot(lsyr):
    title = "Syracuse" + " (n = " + str(lsyr[0]) + " )"
    fig = Figure({  'layout':   { 'title': {'text': title},
                                'xaxis': {'title': {'text':"x"}},
                                'yaxis': {'title': {'text':"y"}},
                                }
                }
    )

    x = [ i for i in range(len(lsyr)) ]
    t = Scatter(x=x, y=lsyr, mode="lines+markers", marker_color = "blue")
    fig.add_trace(t)
    fig.show()
    # fig.write_html('fig.html', include_plotlyjs='cdn')
    return None


def syracuse_l(n):
    # votre code ici 
    l = [ ]
    while n!=1:
        if n%2==0:
            n=n//2
            l.append(n)
        if n%2!=0:
            n=n*3+1
            l.append(n)
    return l

def temps_de_vol(l):
    i=0
    while n!=1:
        if n%2==0:
            n=int(n/2)
        else:
            n=3*n+1
    i=i+1
    return i

def temps_de_vol_en_altitude(l):
    tva=0
    for i in range (len(l)-1):
        if l[i+1]<l[0]:
            tva=i+1
    return tva

def altitude_maximale(l):
    am=l[0]
    for i in range(len(l)):
        if l[i+1]>l[i]:
            am=l[i+1]
    return am

def main():

    # vos appels à la fonction secondaire ici
    lsyr = syracuse_l(15)
    syr_plot(lsyr)
    print(temps_de_vol(lsyr))
    print(temps_de_vol_en_altitude(lsyr))
    print(altitude_maximale(lsyr))


if __name__ == "__main__":
    main()