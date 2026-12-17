[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-appendix-types)

[]()[]()  
# 数据类型说明
 
 
[]()[]()
#### 长度类型
 


 | 名称  | 类型定义  | 描述 
  
 | length  | string | number  | 
用于描述尺寸单位，输入为number类型时，使用px单位；输入为string类型时，需要显式指定像素单位，当前支持的像素单位有：
 
- px：逻辑尺寸单位。
 
- fp6+：字体尺寸单位，会随系统字体大小设置发生变化，仅支持文本类组件设置相应的字体大小。
  
 
 | percentage  | string  | 百分比尺寸单位，如“50%”。 
  
 
 
  
[]()[]()
#### 颜色类型
 


 | 名称  | 类型定义  | 描述 
  
 | color  | string | 颜色枚举字符串  | 
用于描述颜色信息，JS脚本中不支持颜色枚举格式。
 
字符串格式如下：
 
- 'rgb(255, 255, 255)'
 
- 'rgba(255, 255, 255, 1.0)'
 
- HEX格式：'#rrggbb'、'#aarrggbb'。
 
- 枚举格式：'black'、'white'。
  
  
 
 
表1 当前支持的颜色枚举
  


 | 枚举名称  | 对应颜色  | 颜色 
  
 | aliceblue  | #f0f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/idma8IEhQgCe_yKyaAkHow/zh-cn_image_0000002821759465.png) 
 
 | antiquewhite  | #faebd7  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/0LYBoEWGR2aWmGH9tSYw3g/zh-cn_image_0000002793039536.png) 
 
 | aqua  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/v6zKxaIYSN6X973M5JXbjA/zh-cn_image_0000002792879562.png) 
 
 | aquamarine  | #7fffd4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/_FCnBsnhRyet-fz3bxGv2Q/zh-cn_image_0000002821839469.png) 
 
 | azure  | #f0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/O2yGa44KT3CD2jQNUfj3iQ/zh-cn_image_0000002821759467.png) 
 
 | beige  | #f5f5dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/eKaaPi2RTFeTGgPDKvkZoQ/zh-cn_image_0000002793039538.png) 
 
 | bisque  | #ffe4c4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/aHIx8q0-QLuqyZdUEzNwnw/zh-cn_image_0000002792879564.png) 
 
 | black  | #000000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/NnwnDKLOQeucT_jlEDEb6A/zh-cn_image_0000002821839471.png) 
 
 | blanchedalmond  | #ffebcd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/L_R3cUc6Snmq4Ype4sFZdg/zh-cn_image_0000002821759471.png) 
 
 | blue  | #0000ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/CYctb2FwQaGyLYIuFxexmA/zh-cn_image_0000002793039540.png) 
 
 | blueviolet  | #8a2be2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/L5JrFMF3QcyzVjtp6p8ImQ/zh-cn_image_0000002792879566.png) 
 
 | brown  | #a52a2a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/gN0KcaTjRT2q1hgGMeXpUA/zh-cn_image_0000002821839473.png) 
 
 | burlywood  | #deb887  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/NPwqOzvARtGrkziDI-WLbA/zh-cn_image_0000002821759473.png) 
 
 | cadetblue  | #5f9ea0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/hee39rLvR0ayuTlrXOOMVA/zh-cn_image_0000002793039542.png) 
 
 | chartreuse  | #7fff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/fXRrKsvuS66z0JN34Z-RPA/zh-cn_image_0000002792879568.png) 
 
 | chocolate  | #d2691e  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/NtqCaZSBSU2aWmBlg9eoDQ/zh-cn_image_0000002821839475.png) 
 
 | coral  | #ff7f50  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/JwW_nulMRA6hSj-roOElSA/zh-cn_image_0000002821759475.png) 
 
 | cornflowerblue  | #6495ed  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/0rYPtsZvTrSU9mYpMo1VEQ/zh-cn_image_0000002793039544.png) 
 
 | cornsilk  | #fff8dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/m1J_4kPfSKuVUz5Kgefzzg/zh-cn_image_0000002792879570.png) 
 
 | crimson  | #dc143c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/CHwtgO6VQKSu-bhR5z3fhQ/zh-cn_image_0000002821839477.png) 
 
 | cyan  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/xyMO5_KrS2KBO4hF-VHWYw/zh-cn_image_0000002821759477.png) 
 
 | darkblue  | #00008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/weUcnMWjSHe32lrlbiP5yQ/zh-cn_image_0000002793039546.png) 
 
 | darkcyan  | #008b8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/deyT3HJjT3KeH6JZ0XBoOA/zh-cn_image_0000002792879572.png) 
 
 | darkgoldenrod  | #b8860b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/Zveea3H_RauIZ-gq9ufS8w/zh-cn_image_0000002821839479.png) 
 
 | darkgray  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/fw160w-OTB6-0UrRlS2sZA/zh-cn_image_0000002821759479.png) 
 
 | darkgreen  | #006400  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/MwEIc9J5Q7Ohz5q6FkI0BA/zh-cn_image_0000002793039548.png) 
 
 | darkgrey  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/N0Hf1xMNQqO8n2VZsebNjg/zh-cn_image_0000002792879574.png) 
 
 | darkkhaki  | #bdb76b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/HjMPilP7QxaGs97jEP1LNg/zh-cn_image_0000002821839481.png) 
 
 | darkmagenta  | #8b008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/1cLBFUKuRdGET09PAUlzTA/zh-cn_image_0000002821759481.png) 
 
 | darkolivegreen  | #556b2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/WOMEoUS6T5yxb5mbplKHyA/zh-cn_image_0000002793039550.png) 
 
 | darkorange  | #ff8c00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/rNvn-fbITyWkjrinvQshnQ/zh-cn_image_0000002792879576.png) 
 
 | darkorchid  | #9932cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/QN-8Pm-TTTmxRWHfUtw3qQ/zh-cn_image_0000002821839483.png) 
 
 | darkred  | #8b0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/54e2cRDKSGmxtp2GfHBPvA/zh-cn_image_0000002821759483.png) 
 
 | darksalmon  | #e9967a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/BU0pbxpTT_K7vxLgcGJTzw/zh-cn_image_0000002793039552.png) 
 
 | darkseagreen  | #8fbc8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/TK0wtXUpRFe20MItU80Hew/zh-cn_image_0000002792879580.png) 
 
 | darkslateblue  | #483d8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/Q07SzynbS_SqdiGRM8zVSA/zh-cn_image_0000002821839485.png) 
 
 | darkslategray  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/j8jSLusfRiWVyA0NRkh-rQ/zh-cn_image_0000002821759485.png) 
 
 | darkslategrey  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/zY60_UqmTqCwHSdbQaVv1w/zh-cn_image_0000002793039554.png) 
 
 | darkturquoise  | #00ced1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/LDZVZJRyTuCxvDZbrr-CEQ/zh-cn_image_0000002792879582.png) 
 
 | darkviolet  | #9400d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/BPmQEra7TQu2yzWBxasy2Q/zh-cn_image_0000002821839487.png) 
 
 | deeppink  | #ff1493  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/6-5lidqoS564wTSbsTh5aw/zh-cn_image_0000002821759487.png) 
 
 | deepskyblue  | #00bfff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/Hb-8OM_1RAy5fmapw2vljw/zh-cn_image_0000002793039556.png) 
 
 | dimgray  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/V0GxYe7mQueO-EPdgqzVKg/zh-cn_image_0000002792879584.png) 
 
 | dimgrey  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/m3NKiLxBS3Gv8o_wHICmBA/zh-cn_image_0000002821839489.png) 
 
 | dodgerblue  | #1e90ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/MYPR_uBNRTa95_7VhcSY0g/zh-cn_image_0000002821759489.png) 
 
 | firebrick  | #b22222  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/HFxrp0gzQg2U89CXzUTQqQ/zh-cn_image_0000002793039558.png) 
 
 | floralwhite  | #fffaf0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/sZhkN6xGRs-nRLevxW1_ig/zh-cn_image_0000002792879586.png) 
 
 | forestgreen  | #228b22  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/DVccsykcRlCp_DZW87awJg/zh-cn_image_0000002821839491.png) 
 
 | fuchsia  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/VP8n1SP2QbGk2qkPBLgSSA/zh-cn_image_0000002821759491.png) 
 
 | gainsboro  | #dcdcdc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/hfh7wpIWSAW6Srdn65ILtw/zh-cn_image_0000002793039560.png) 
 
 | ghostwhite  | #f8f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/CwQahr0qSiGc2Mw0TtOOoA/zh-cn_image_0000002792879588.png) 
 
 | gold  | #ffd700  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/LfZYADkFQuieVZLzy3PJbg/zh-cn_image_0000002821839493.png) 
 
 | goldenrod  | #daa520  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/s9b0adaVS_SbE5O7lGGxqQ/zh-cn_image_0000002821759493.png) 
 
 | gray  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/UQotAh_NSHi6arydwB2qwg/zh-cn_image_0000002793039562.png) 
 
 | green  | #008000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/J4U9DPHhSCKOiYeGDTA0Hg/zh-cn_image_0000002792879590.png) 
 
 | greenyellow  | #adff2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/3qejyeVcT0-X3kJHGLPCbg/zh-cn_image_0000002821839495.png) 
 
 | grey  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/bc6EYqlWS2mUrtjcoYM9Gw/zh-cn_image_0000002821759495.png) 
 
 | honeydew  | #f0fff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/IMsp45tcTRysplR0d3ifrw/zh-cn_image_0000002793039564.png) 
 
 | hotpink  | #ff69b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/soxHojCDQ7S_tOknOjoyHQ/zh-cn_image_0000002792879592.png) 
 
 | indianred  | #cd5c5c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/goAD2mzcQgW-dVrf1EUa5Q/zh-cn_image_0000002821839497.png) 
 
 | indigo  | #4b0082  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/xc5zelwETXi8Qo00bhE3YA/zh-cn_image_0000002821759497.png) 
 
 | ivory  | #fffff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/rhrQgf8eRLeizS9OJOuwSg/zh-cn_image_0000002793039566.png) 
 
 | khaki  | #f0e68c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/pqc0pvUQRjGCxI8sykLsbg/zh-cn_image_0000002792879594.png) 
 
 | lavender  | #e6e6fa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/Td9W1bfPRHWhJR8jCfdlYQ/zh-cn_image_0000002821839499.png) 
 
 | lavenderblush  | #fff0f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/J09jrhNvSbSzola68Gp9AA/zh-cn_image_0000002821759499.png) 
 
 | lawngreen  | #7cfc00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/lwihlGhOTC2VNENHf52Xfg/zh-cn_image_0000002793039568.png) 
 
 | lemonchiffon  | #fffacd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/7cg9lPhXTseOsRmhQGOxtg/zh-cn_image_0000002792879596.png) 
 
 | lightblue  | #add8e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/lVZjNdJgRz2cz863he8kkw/zh-cn_image_0000002821839501.png) 
 
 | lightcoral  | #f08080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/gB-aGnF0SOCwcsR8d--RmQ/zh-cn_image_0000002821759501.png) 
 
 | lightcyan  | #e0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/_A-gMn33QdajHyrhlgauJw/zh-cn_image_0000002793039570.png) 
 
 | lightgoldenrodyellow  | #fafad2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/2HnLCik3SRegAtuunkZlyg/zh-cn_image_0000002792879598.png) 
 
 | lightgray  | #d3d3d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/UsiekbBkR_m9KIpytLOn9g/zh-cn_image_0000002821839503.png) 
 
 | lightgreen  | #90ee90  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/5weUSeAgR-GLwznU4E2sfQ/zh-cn_image_0000002821759505.png) 
 
 | lightpink  | #ffb6c1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/wV5o4_gqTWeOm6VXhxkfAg/zh-cn_image_0000002793039572.png) 
 
 | lightsalmon  | #ffa07a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/sR1w2cjCQwmiazkF9YUWQA/zh-cn_image_0000002792879600.png) 
 
 | lightseagreen  | #20b2aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/ERrnogmlSQ-tN6FyzfEaXQ/zh-cn_image_0000002821839505.png) 
 
 | lightskyblue  | #87cefa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/dMnLvnL6Q8Wd-i09tJQa9w/zh-cn_image_0000002821759507.png) 
 
 | lightslategray  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/byS1QpzTTu6fbP219pV6Xw/zh-cn_image_0000002793039574.png) 
 
 | lightslategrey  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/CtcwXV0xT-6whtDL9-9Afg/zh-cn_image_0000002792879602.png) 
 
 | lightsteelblue  | #b0c4de  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/6GQkAu8cSpmHgtdKuY6-1Q/zh-cn_image_0000002821839507.png) 
 
 | lightyellow  | #ffffe0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/f_rDq-5NSROopPJYdiLx5A/zh-cn_image_0000002821759509.png) 
 
 | lime  | #00ff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/XTwvSz08T4u72vlP6_-g4Q/zh-cn_image_0000002793039576.png) 
 
 | limegreen  | #32cd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/iowE-ObnQp6hg3SRIcRaZQ/zh-cn_image_0000002792879604.png) 
 
 | linen  | #faf0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/v-d1hNuHTjyd8q-KfRRpdQ/zh-cn_image_0000002821839509.png) 
 
 | magenta  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/DF2268Q3SQ6pD3OOBl05dg/zh-cn_image_0000002821759511.png) 
 
 | maroon  | #800000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/tkEo15YlSTWL9IuGoVMItQ/zh-cn_image_0000002793039578.png) 
 
 | mediumaquamarine  | #66cdaa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/aRKg0wQZQ2SNcWlRcz-x8Q/zh-cn_image_0000002792879606.png) 
 
 | mediumblue  | #0000cd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/ghytwFhiQbKLnzeiSE0uKA/zh-cn_image_0000002821839511.png) 
 
 | mediumorchid  | #ba55d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/IajrII88RV-MFbE0iftq8A/zh-cn_image_0000002821759513.png) 
 
 | mediumpurple  | #9370db  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/cPrgmMdARRqIwu4TrP-FKQ/zh-cn_image_0000002793039580.png) 
 
 | mediumseagreen  | #3cb371  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/g3aNRA7RQz2ipaulWI_tXg/zh-cn_image_0000002792879608.png) 
 
 | mediumslateblue  | #7b68ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/psmZLbM_TKmt-Z1avtoGZA/zh-cn_image_0000002821839513.png) 
 
 | mediumspringgreen  | #00fa9a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/gkdYFnMCRtGitOH0phQtgw/zh-cn_image_0000002821759515.png) 
 
 | mediumturquoise  | #48d1cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/Q4Pu9xeLQuKO-Dnt9kjafA/zh-cn_image_0000002793039582.png) 
 
 | mediumvioletred  | #c71585  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/jlm_AM2tQ_yyu3RAng3_yw/zh-cn_image_0000002792879610.png) 
 
 | midnightblue  | #191970  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/VNyMpa_dQd2NlPP76GPwjQ/zh-cn_image_0000002821839515.png) 
 
 | mintcream  | #f5fffa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/57nvlvO2RbGPj3pZtb9slQ/zh-cn_image_0000002821759517.png) 
 
 | mistyrose  | #ffe4e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/E2laBXtjQ56vgQHv2jBUOg/zh-cn_image_0000002793039584.png) 
 
 | moccasin  | #ffe4b5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/ZY6f3JbgSQWVCP2hEU0Dgg/zh-cn_image_0000002792879614.png) 
 
 | navajowhite  | #ffdead  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/PiKrqkLHTu2agUCS8ZHbCA/zh-cn_image_0000002821839517.png) 
 
 | navy  | #000080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/Xekv4-pZSU2MOZadt7RcLw/zh-cn_image_0000002821759519.png) 
 
 | oldlace  | #fdf5e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/iFi_eBSXTiafomm8hKmT3w/zh-cn_image_0000002793039586.png) 
 
 | olive  | #808000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/up-NaCcvSZ60mKT4Sn7n9g/zh-cn_image_0000002792879616.png) 
 
 | olivedrab  | #6b8e23  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/EGuNP73oQhOL6ZzocXOkqQ/zh-cn_image_0000002821839519.png) 
 
 | orange  | #ffa500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/Amns0TnITA2n2DfAGsaGKA/zh-cn_image_0000002821759521.png) 
 
 | orangered  | #ff4500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/SLo6I1MiR0etu-EXAP9GbA/zh-cn_image_0000002793039588.png) 
 
 | orchid  | #da70d6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/I_ySdW6iT0SLtOG3IxUMdw/zh-cn_image_0000002792879618.png) 
 
 | palegoldenrod  | #eee8aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/xtJYDlf2TtmyBNMl0eTlxg/zh-cn_image_0000002821839521.png) 
 
 | palegreen  | #98fb98  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/xM53pKR1QmePTEn3rJz96g/zh-cn_image_0000002821759523.png) 
 
 | paleturquoise  | #afeeee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/qaYUezCLRCWJ6va4SKB6iA/zh-cn_image_0000002793039590.png) 
 
 | palevioletred  | #db7093  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/rjUGEu2kTtKwQFP8IED6Jw/zh-cn_image_0000002792879620.png) 
 
 | papayawhip  | #ffefd5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/3ngkLbrEQDqcBMRZKlHAcg/zh-cn_image_0000002821839523.png) 
 
 | peachpuff  | #ffdab9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/ka-di7aITzCtX4GoSfv6Ow/zh-cn_image_0000002821759525.png) 
 
 | peru  | #cd853f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/Mr1ReWPWR4yO_cIPjWSksg/zh-cn_image_0000002793039592.png) 
 
 | pink  | #ffc0cb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/DEvi0u8zRMqNR5QwuJwZ2Q/zh-cn_image_0000002792879622.png) 
 
 | plum  | #dda0dd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/Br8hVFL1RxqJS1BYT111PA/zh-cn_image_0000002821839525.png) 
 
 | powderblue  | #b0e0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/7s9lYgdGSAaHRbREXeVoNQ/zh-cn_image_0000002821759527.png) 
 
 | purple  | #800080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/_ZC63_SYTCyvgOrDnlAXSQ/zh-cn_image_0000002793039594.png) 
 
 | rebeccapurple  | #663399  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/ZDN827mLQJyH95MKXjJdUg/zh-cn_image_0000002792879624.png) 
 
 | red  | #ff0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/Jih_2Y0hQ1ie0gMXKZy9HA/zh-cn_image_0000002821839527.png) 
 
 | rosybrown  | #bc8f8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/m2lNIB_jS2evYO7UqQUNNQ/zh-cn_image_0000002821759529.png) 
 
 | royalblue  | #4169e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/B3Pb1mT2RW6e6bpf-sovpw/zh-cn_image_0000002793039596.png) 
 
 | saddlebrown  | #8b4513  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/qMv7Z91TSnKiXh4SkK3nDA/zh-cn_image_0000002792879626.png) 
 
 | salmon  | #fa8072  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/P2ZSsGi0QJaDphBNmjYSaw/zh-cn_image_0000002821839529.png) 
 
 | sandybrown  | #f4a460  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/L71WM3h9TbKWaMe7PiUDuA/zh-cn_image_0000002821759531.png) 
 
 | seagreen  | #2e8b57  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/yAOZMrTBQ7C-AE1ZTtXEWg/zh-cn_image_0000002793039598.png) 
 
 | seashell  | #fff5ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/guVA4-aERhilFHw0ZBcMlA/zh-cn_image_0000002792879628.png) 
 
 | sienna  | #a0522d  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/XflOzCu-Rou2SKi09-c7WQ/zh-cn_image_0000002821839531.png) 
 
 | silver  | #c0c0c0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/DniuVkhmR_uad2jRDDe7kw/zh-cn_image_0000002821759533.png) 
 
 | skyblue  | #87ceeb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/pDQ9BqJoSwiweejMnast6w/zh-cn_image_0000002793039600.png) 
 
 | slateblue  | #6a5acd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/vMaLnsV2R6mTxzbatqZQFw/zh-cn_image_0000002792879630.png) 
 
 | slategray  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/MZMbmJRCR4SL5aUjb66_lg/zh-cn_image_0000002821839533.png) 
 
 | slategrey  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/pYwSv1SFRWq2piN5doSC_w/zh-cn_image_0000002821759535.png) 
 
 | snow  | #fffafa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/4WkKa-icRY-Ost5K-OaFEA/zh-cn_image_0000002793039602.png) 
 
 | springgreen  | #00ff7f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/bQ7z0lN_Re2gQ3DQyiek4w/zh-cn_image_0000002792879632.png) 
 
 | steelblue  | #4682b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/hQG7bGBXQWmv09TYzSPjMA/zh-cn_image_0000002821839535.png) 
 
 | tan  | #d2b48c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/Vu1x8ak5QTqpl5RRw83qGg/zh-cn_image_0000002821759537.png) 
 
 | teal  | #008080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/6JraYHonSJOh7K7FIVVjyw/zh-cn_image_0000002793039604.png) 
 
 | thistle  | #d8bfd8  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/2TNCPZS5Tsqw_6Gosw1IVg/zh-cn_image_0000002792879634.png) 
 
 | tomato  | #ff6347  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/guSOddhgSbKDnAu2u5rPKw/zh-cn_image_0000002821839537.png) 
 
 | turquoise  | #40e0d0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/EGGgRYLLRWKwnz4uhbB6HQ/zh-cn_image_0000002821759539.png) 
 
 | violet  | #ee82ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/FgAv154hSaag9M5gxSovYg/zh-cn_image_0000002793039606.png) 
 
 | wheat  | #f5deb3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/IDCIpQm8QqqvE-3lxMon7A/zh-cn_image_0000002792879636.png) 
 
 | white  | #ffffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/R-B9N_4pRbSLbuPteh0Gbg/zh-cn_image_0000002821839539.png) 
 
 | whitesmoke  | #f5f5f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/V4xziq4YR8aJkISSHGGpnw/zh-cn_image_0000002821759541.png) 
 
 | yellow  | #ffff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/mxen3JlIRM-sfnETBvUD1w/zh-cn_image_0000002793039608.png) 
 
 | yellowgreen  | #9acd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/MWlx9WJhR-2aCzQZoYPl7w/zh-cn_image_0000002792879638.png)
