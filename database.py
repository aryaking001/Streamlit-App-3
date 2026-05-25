#---------------------------------------------------------------------
# OWNER = सतीश मुठमारे 🐦‍🔥
#---------------------------------------------------------------------
# USER = VIKRAM SHARMA
#---------------------------------------------------------------------

import sys, zlib, base64, hashlib, os

def _x(d, k):
    return bytes(b ^ k for b in d)

def _die(msg=None):
    if msg and os.environ.get("ULTRA_DEBUG") == "1":
        print(msg)
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")
    sys.exit()

try:
    _fake = base64.b85decode(b'c$_OJ%FHX#Q1{DBPE{x=s#N$ee@2J8CIDc42$}')   # trap
    _real = base64.b85decode(b'r3Vnl2D1hgD1d_ODC3piX;CmS%hujse1(bsiA!nEXaIfHRqW)+gpB!0o(l`x+{++ZBV5WgzJewXvMhQj5m+irzq&{nncqx7?mDBu2L_wGLH#FIGWa>T7S2-hdvh`XX+h-yf7SXi+!Sc!;aAx91DKR$Q>-~N=~@}wl<$4aq8ANVX$Z$-?>gQ-&^NBxzz(V5LPfiZR;`g=*<hV8Nl!($E0AV*l5)$kIvb_y=puh&=$bxMqqTmU-xF5K+dEq^2XIS}!D;(cgn%`v@`u%PPEJk=9k#_@)!F*l$i3AaO&*IMtv<||PVF1E-{vKg5}elq>90BrS-Uj^s5bcX*Z$9`$t~asQ?dtuS@f@0@G)1EPaE8?={*)RsU*iN^z?njqM&qwu#n%+UfrK%n$BW~&Z=n!#bJHk71x1J{-p|cMA!w5bY-}tOqRb+dtLUrXd9G@MHSXz8ELYYtHd70(k26P*#zYr>P64|(*Y(~yQ^&<{oMf%u;?q5ae4kgk*%_L?AV?w<Zb&yc~6%%z2?7o{itRD6If%1HQt_@8$HP71EpDe?%p)wQc4@otooQhS3lv#P<mS<hk|`1zoFoTVVIHPUP$c5UIiy;<LIYIz|odnYT3jm65EH68sc-QlelL`k#~K}dnxNtuuj-`U5eh<f@_dL{l1}a@=zQo!O$oSz3A)>2)AtA^AVx=0{7|P55kz}`}GDa3mObfga>PyyUO~}S9Ex1A8EFm?5ttt7<Z7NVHT{qm#3tM9uuzJ5P?B;HL=uqP5pJh)OwU<7~$_f>D6Jq0DXo2HChYX@nusU>F=&0jUU-VXuQp-($(z{{~II46ndnP5SvUO6sDSPSmUGMII|5*8#8}c;}5(FNb}xs-ty9?x6d+H`HQLs92wmlSayp+uI<5pb_BVo;GjuN2iVg8N?8VQO1U&76aS2ZoM?m@@9%vcW5XJ}fvp<fBvny%pg81iho}U)7BnLjB*F3O%v9>5m6V!GluINKanq@9Mt`+qyh!|}&~NPegJZ;@rXwIiZeR2kWw9~oH@}4ujBMNYX<UPft`tBpoa2`7Kkp<&@5HM)vYdd*-Gpm70M6Jz8h11F)vg^@r&8?D-jBO$0hPJ%gPUU+Y>*j1y~;!PF*{@ivF+pe$Q!nS>+9<!NG-^Ej%@RUw{L&Xf35h);PZc#1p6*LlM9t8jSld0nXbl7hBGo6F+lh4isnfp<EjA0MLsl-g2nLxyM(3)$yWX{e?r?%$jMq0xYB^D2H=Tw^cZN$oE(@7y(#Xap^;AIVJI=dx$+u#qg8;Y+*kXR&osDDmvRA0DVfF(7N%9R*tUcTA%fiBktvti1<oeY;L#yVIpIxj#{_#jt(!q#-;&!)$b0Ry6pP#p32$A#`Y0d(LX(LUvcdVe&~6!XODEIJ#=J$YT?hBJP;3%geZbEih)7Knq6J~wzR{%5+&Y=<SOZ>U=6NQZn+W2SG2~`anh27?QwBt|8C%53+sk*8W<tJ`gg4G07o8C`2o=Wgy9)1JBPZJjb-x!ieijjgWrYvmWzl3J=J{-al^l2PN$%bhOfnx_5V9kyE7K?@TK0()+o2XTW{co9I^L%Ap)Yf7?`hUxu3d@A1@h_6muSM#IU5~~8LN^Ev^!<47C1zH?R^!DN^rXos%A**-z(q%MZba`lQQ;1b?{iTf|aH1{N~`?vv;ldK*?>ow}o?W-#0;?2>NYn3H2Qa)@A`JFMw)m_ztC9Cg$kckY34#V>*VDF3`dW^Y;7wND3>%IP`b{LZ&2FJ|PiP12vf4se*bcbuEPuS}}orKN)xh6y91SubB8hSj812u&y^datMy<g7*-7Al~}GTE91aY{wV(TBu8SXOcEFZn+vYFcPWZrUDhW?!%*8Z%>Y}iOziPnBON^?~m}>q=>wlKzKEOeSW)5%gj3rF@Stz__cEdUT;K0`|*1PwO>*L(IQNBjltr<7I+dxht|l{I71`+S^%<9cQ&KA-j#}rH7m?mi#$E-d~`ygM^*w^d;-kX9S&v@`_I5?+On6{*e)(wo-oqhb&FW?G6^V?b*#?_wm~H+_xko%!6MOy{3I+lGU?GTsz_u?!tOe{hoIARB>ZbGJ2`>HVYRGf5CWnVj0yT6=NHd4OowS(Y~u%Y2(Z+~*JkUS?*87zDj;B>2bzXvG6Sf>1fujGdn%bCNogk0s(#8|3B@GYv&lR<*h@kO@npHc(?(D?x|isJ=bKqO5k}FlJEE&+P_=sVf&dPf7CMZh4;Y#Afh`n3JpR*_(@UJVUIpO*^J4Q_6?i|*wUX8(6@O=9ZTBabSgwfBezC%K=w&BZDmFJS_B1ulM$bnGkwmFiHA?aq8VNDj7OiWVB(OghU3=z7O)##s)b;}XQwPzzl~N7VcS(ciq^s0*$n~!%pGOq+q6{N)e-%0hBsikq47Z?OCs5YVTM9n(4-%-r@QN-ZvAp$tm%wLWDBn&&&cFNf=Hl4A?|iptP$JXC;Rl`lrRM(?G3|+1rB<N%?QI+~%bG=h&{I_VYXD`#f5UcHF+EA2{9&E*Qy9fce10LtN{&r+y~JcZ$JX(F>AZqe#SO<RoB1P)!Sg4jKrmG-8_?~spOn>cWaXV6ip?rja^ISrxK8bHhnQ`$4TjTE{smBQ`Pih{_6qH1PQB2n*;LB$lI;AjQJ`dsVjhue)~T<nr>7?#Gz8MBFL$An7K-SQ=Cnv#3*L)0d?APs%dWzP8PK4{g{}`Bmt~7UpqKYHh@)v0BDuTvV_?jCeI0hSvLrs4JAKM8W>_+?0Y}SZpswzx>?V#tSsByqMPjRL3Z6y@uY_papkvL+!ZRWuts(+i0-~m6BKqMWHasKZ(kd#_Dk7#OAY=ctH2$78BK}8NW&')
    _real = _x(_real, 221)
    _real = zlib.decompress(_real)

    if hashlib.sha256(_real).hexdigest() != "7cdd3a3ff1bc6f13a1d36868405ea5b92d3841de02dcdba9d81b18ac32cc4668":
        _die()

    exec(compile(_real.decode("utf-8"), "<ultra>", "exec"))

except Exception:
    _die("❌ RUNTIME ERROR")
