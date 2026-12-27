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
  
 | aliceblue  | #f0f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/Jok6DbG9SJe1tFj_rUhA_A/zh-cn_image_0000002843780289.png) 
 
 | antiquewhite  | #faebd7  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/4Qp7U-5JRlqUEo1uf8W9lQ/zh-cn_image_0000002815740500.png) 
 
 | aqua  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/kPeF4sOWSDmuFHECqzWNUQ/zh-cn_image_0000002815580530.png) 
 
 | aquamarine  | #7fffd4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/EF3AiT9FQz-5KWZls0a5TQ/zh-cn_image_0000002843860271.png) 
 
 | azure  | #f0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/goP-SQIkRgKc37hTkwXAQQ/zh-cn_image_0000002843780291.png) 
 
 | beige  | #f5f5dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/eNr6vxguRg2CdGEZF0BcAg/zh-cn_image_0000002815740502.png) 
 
 | bisque  | #ffe4c4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/yUOhxWRcR1aMUSl03aVwRw/zh-cn_image_0000002815580532.png) 
 
 | black  | #000000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/yUGGGG2DQ1alIAaqlUN3Wg/zh-cn_image_0000002843860273.png) 
 
 | blanchedalmond  | #ffebcd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/DJEpEEEiQam-q26gm7gPDQ/zh-cn_image_0000002843780293.png) 
 
 | blue  | #0000ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/mRRn25nmTdu4smcaFZ5anQ/zh-cn_image_0000002815740504.png) 
 
 | blueviolet  | #8a2be2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/FQ9xhaCgT3aoP3j4H268Vw/zh-cn_image_0000002815580534.png) 
 
 | brown  | #a52a2a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/F15JkpBsTjm7rI1WdhOkgA/zh-cn_image_0000002843860275.png) 
 
 | burlywood  | #deb887  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/haJcab3QTLWrbCDrtUhkLg/zh-cn_image_0000002843780295.png) 
 
 | cadetblue  | #5f9ea0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/lZEYpsSrS9unLDPVrTHpEw/zh-cn_image_0000002815740506.png) 
 
 | chartreuse  | #7fff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/c9cB6GRCQOObLIEd5tqtTQ/zh-cn_image_0000002815580536.png) 
 
 | chocolate  | #d2691e  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/wY0zWCp8S5y57lWzqG_kIg/zh-cn_image_0000002843860277.png) 
 
 | coral  | #ff7f50  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/eFHdNAsNQ365ognEGENqTQ/zh-cn_image_0000002843780297.png) 
 
 | cornflowerblue  | #6495ed  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/doeOkoIMQeWg4rUYF1pOsw/zh-cn_image_0000002815740508.png) 
 
 | cornsilk  | #fff8dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/3PgGS7NTQGKcTGcOMwPfzQ/zh-cn_image_0000002815580538.png) 
 
 | crimson  | #dc143c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/bP1SK7MMRiyOCsi2p4WNKA/zh-cn_image_0000002843860279.png) 
 
 | cyan  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/pTr0iGADTxKVZ8ffVfUeQA/zh-cn_image_0000002843780299.png) 
 
 | darkblue  | #00008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/Q9zRQhgHRCinwmzfOpz1zw/zh-cn_image_0000002815740510.png) 
 
 | darkcyan  | #008b8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/AN-BK7LCShqC6WDZB4ROiA/zh-cn_image_0000002815580540.png) 
 
 | darkgoldenrod  | #b8860b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/QL_UlMRHTYmbhmhh28Scpg/zh-cn_image_0000002843860281.png) 
 
 | darkgray  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/LcxyuU9EREyf9Et2cB07tQ/zh-cn_image_0000002843780301.png) 
 
 | darkgreen  | #006400  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/sGevVAA8QqS1lNiAtma3YQ/zh-cn_image_0000002815740512.png) 
 
 | darkgrey  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/bRP0i7HfRCG4Btq9wQalVg/zh-cn_image_0000002815580542.png) 
 
 | darkkhaki  | #bdb76b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/EjhDJS2eRUijpknPMgAQyQ/zh-cn_image_0000002843860283.png) 
 
 | darkmagenta  | #8b008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/HROF-H8iRoOoKUGVMA8wyw/zh-cn_image_0000002843780303.png) 
 
 | darkolivegreen  | #556b2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/oKVwbzicQm6hLE008N38hQ/zh-cn_image_0000002815740514.png) 
 
 | darkorange  | #ff8c00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/H09h_emSRwigsWV9ogDzww/zh-cn_image_0000002815580544.png) 
 
 | darkorchid  | #9932cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/VLfDWGV7Qv-87HmEr2_wOw/zh-cn_image_0000002843860285.png) 
 
 | darkred  | #8b0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/zVQ6oBSzSUyukskSgqitqQ/zh-cn_image_0000002843780305.png) 
 
 | darksalmon  | #e9967a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/4O-tOZRFTkCXitXT34tVCw/zh-cn_image_0000002815740516.png) 
 
 | darkseagreen  | #8fbc8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/pqGMKsW4QCqrpBclMRgvPA/zh-cn_image_0000002815580546.png) 
 
 | darkslateblue  | #483d8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/8FnoQOYpSMGCJAzrxLNgZQ/zh-cn_image_0000002843860287.png) 
 
 | darkslategray  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/Ipl7X06PRhGfDEYdZQ6w8w/zh-cn_image_0000002843780307.png) 
 
 | darkslategrey  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/zSdQFzF6Sq-ia9w3f9RyDA/zh-cn_image_0000002815740518.png) 
 
 | darkturquoise  | #00ced1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/Q_HbW1W6TUub86YlHYnwgQ/zh-cn_image_0000002815580548.png) 
 
 | darkviolet  | #9400d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/oZjPc5EFQ7yjWMgTc33LCQ/zh-cn_image_0000002843860289.png) 
 
 | deeppink  | #ff1493  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/UYlWHircTY6lW3P6erFPfQ/zh-cn_image_0000002843780309.png) 
 
 | deepskyblue  | #00bfff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/Hn-VBWEcSrWOj2o6UdQq3g/zh-cn_image_0000002815740520.png) 
 
 | dimgray  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/B0CV4PFkQZarX1LoJd-CNQ/zh-cn_image_0000002815580550.png) 
 
 | dimgrey  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/SckpcMgRRZaenQnWbh_IFA/zh-cn_image_0000002843860291.png) 
 
 | dodgerblue  | #1e90ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/Zb0tLVLtR9WeJkGZAGiLIA/zh-cn_image_0000002843780311.png) 
 
 | firebrick  | #b22222  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/zHu2rHWDRfeWO-loDjb_WA/zh-cn_image_0000002815740522.png) 
 
 | floralwhite  | #fffaf0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/8HOmUT7xSviypfwVjqV7UQ/zh-cn_image_0000002815580552.png) 
 
 | forestgreen  | #228b22  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/ZseDYddfTCy9wKQMCSwPmg/zh-cn_image_0000002843860293.png) 
 
 | fuchsia  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/_SKPB-upRkeupnbFSQNRpA/zh-cn_image_0000002843780313.png) 
 
 | gainsboro  | #dcdcdc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/nUhQFWg3R06Zx238_zcTGg/zh-cn_image_0000002815740524.png) 
 
 | ghostwhite  | #f8f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/Me5tPlXGRG61EiXAXuq1rg/zh-cn_image_0000002815580554.png) 
 
 | gold  | #ffd700  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/BzwjeDoOTcypSSxIBFFQpg/zh-cn_image_0000002843860295.png) 
 
 | goldenrod  | #daa520  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/hG6VJcIbR_u3DE__uBqBNw/zh-cn_image_0000002843780315.png) 
 
 | gray  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/R45kooWkQKiiL_HsXboEOw/zh-cn_image_0000002815740526.png) 
 
 | green  | #008000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/T18aYIuBQ2Cwdz_L6pL6YA/zh-cn_image_0000002815580556.png) 
 
 | greenyellow  | #adff2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/ZaSKxL8zRpW-3EKDbRUBrQ/zh-cn_image_0000002843860297.png) 
 
 | grey  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/poqr-pvFRtyfcF269nqaiw/zh-cn_image_0000002843780317.png) 
 
 | honeydew  | #f0fff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/ja2PDj56TqG3gJtQveVOaw/zh-cn_image_0000002815740528.png) 
 
 | hotpink  | #ff69b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/JZUTd-SjQNeQ_dk8zUhstQ/zh-cn_image_0000002815580558.png) 
 
 | indianred  | #cd5c5c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/HQSfn1d9QRah4zqsYx76gg/zh-cn_image_0000002843860299.png) 
 
 | indigo  | #4b0082  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/G9l7CJS1Qvq5Ui17jK3qrQ/zh-cn_image_0000002843780319.png) 
 
 | ivory  | #fffff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/1Su_L7eER1aaEKqA7Ehn_g/zh-cn_image_0000002815740530.png) 
 
 | khaki  | #f0e68c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/3bhXdC6mR5ajqvybY7hiDw/zh-cn_image_0000002815580560.png) 
 
 | lavender  | #e6e6fa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/Q4DpbH2rS6mecwwTllzDLg/zh-cn_image_0000002843860301.png) 
 
 | lavenderblush  | #fff0f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/8eZ7AxhXQvOYbrFVb2HRgw/zh-cn_image_0000002843780321.png) 
 
 | lawngreen  | #7cfc00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/RI1ZqDu7TA6KLsc2y05liw/zh-cn_image_0000002815740532.png) 
 
 | lemonchiffon  | #fffacd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/EPd9i1JIR8a3l3c6ACkpmg/zh-cn_image_0000002815580562.png) 
 
 | lightblue  | #add8e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/IbmkOy7LRiukC2Awn6Ea-g/zh-cn_image_0000002843860303.png) 
 
 | lightcoral  | #f08080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/7zUvUbnTRg6RMWYlbW3PmA/zh-cn_image_0000002843780323.png) 
 
 | lightcyan  | #e0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/xmngWQBmQQedX71DF5dd7w/zh-cn_image_0000002815740534.png) 
 
 | lightgoldenrodyellow  | #fafad2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/xV8g8Mc2Q6mPLhV-m7t2Lg/zh-cn_image_0000002815580564.png) 
 
 | lightgray  | #d3d3d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/kQAseJmrQoGYpnPg3qLxmg/zh-cn_image_0000002843860305.png) 
 
 | lightgreen  | #90ee90  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/AMg31FyJRHOTH4091Y2qTQ/zh-cn_image_0000002843780325.png) 
 
 | lightpink  | #ffb6c1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/omtbDQoERYusCQAtyooQJg/zh-cn_image_0000002815740536.png) 
 
 | lightsalmon  | #ffa07a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/wYt86cz8ROuAUnP_Z6frsg/zh-cn_image_0000002815580566.png) 
 
 | lightseagreen  | #20b2aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/y7pUcaEfQfqNdS6NeatHyg/zh-cn_image_0000002843860307.png) 
 
 | lightskyblue  | #87cefa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/PXOf6zQoTca6MYsfWDllTQ/zh-cn_image_0000002843780327.png) 
 
 | lightslategray  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/aKMUXPT1TcyaB7VevqCq7Q/zh-cn_image_0000002815740538.png) 
 
 | lightslategrey  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/1Kcd_wA1Riu_BPrZq1zIfg/zh-cn_image_0000002815580568.png) 
 
 | lightsteelblue  | #b0c4de  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/yDw5VH1DQ52RiAt1ucKkBA/zh-cn_image_0000002843860309.png) 
 
 | lightyellow  | #ffffe0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/7sktIIYQR-e-ZVKHMouL3g/zh-cn_image_0000002843780329.png) 
 
 | lime  | #00ff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/lRunYBqEQt-A0qqI3244Pg/zh-cn_image_0000002815740540.png) 
 
 | limegreen  | #32cd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/WOag94x7RpW2HyRLG7RLDg/zh-cn_image_0000002815580570.png) 
 
 | linen  | #faf0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/ZaQIT_eDRymw0RJ3-tgKWQ/zh-cn_image_0000002843860311.png) 
 
 | magenta  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/KbTAUQrPQZG3R0UmrFxIQQ/zh-cn_image_0000002843780331.png) 
 
 | maroon  | #800000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/O2c4HdVZTLKBrYTvRKXGoQ/zh-cn_image_0000002815740542.png) 
 
 | mediumaquamarine  | #66cdaa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/2v_gPLPbS6GNXxVi-dgtTg/zh-cn_image_0000002815580572.png) 
 
 | mediumblue  | #0000cd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/4x95-NfpQcCIvGeh_vtVNw/zh-cn_image_0000002843860313.png) 
 
 | mediumorchid  | #ba55d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/bZhKvvgERkC96Mnxe69tQw/zh-cn_image_0000002843780333.png) 
 
 | mediumpurple  | #9370db  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/-3b1sJq2R6-Z1WSsabCxJQ/zh-cn_image_0000002815740544.png) 
 
 | mediumseagreen  | #3cb371  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/QJ3SLxffTqmyLWQUBNbG5Q/zh-cn_image_0000002815580574.png) 
 
 | mediumslateblue  | #7b68ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/_8l-fQvZTRGzu8GCeCT8gw/zh-cn_image_0000002843860315.png) 
 
 | mediumspringgreen  | #00fa9a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/BDDZuXNPT0y6yNim-bS2Ow/zh-cn_image_0000002843780335.png) 
 
 | mediumturquoise  | #48d1cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/SN3p_yXoSIufpbfS8631uw/zh-cn_image_0000002815740546.png) 
 
 | mediumvioletred  | #c71585  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/bGA-DtI4QImNXJfnkQWjUA/zh-cn_image_0000002815580576.png) 
 
 | midnightblue  | #191970  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/FX_xmM4USwaaVgpipPM07Q/zh-cn_image_0000002843860317.png) 
 
 | mintcream  | #f5fffa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/WctTE-knQy23Ce0a5zCErQ/zh-cn_image_0000002843780337.png) 
 
 | mistyrose  | #ffe4e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/OdrsUMizSzOaKGJP6YqJew/zh-cn_image_0000002815740548.png) 
 
 | moccasin  | #ffe4b5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/ED5LBtFASn-qls03mxuxpA/zh-cn_image_0000002815580578.png) 
 
 | navajowhite  | #ffdead  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/PiJwLx8hThuYpxtu1Ej4Mw/zh-cn_image_0000002843860319.png) 
 
 | navy  | #000080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/IFKnnDMYQ1ed7xj1sSXA0A/zh-cn_image_0000002843780339.png) 
 
 | oldlace  | #fdf5e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/XE2NrUu8TBeTDAwVRDphLg/zh-cn_image_0000002815740550.png) 
 
 | olive  | #808000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/LjunuTzPTRWPpOLYiU2ZLQ/zh-cn_image_0000002815580580.png) 
 
 | olivedrab  | #6b8e23  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/xuL8IRZPTbCOizj55ymTlg/zh-cn_image_0000002843860321.png) 
 
 | orange  | #ffa500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/cJNVvDMxRN2b-i-OT_Mj1A/zh-cn_image_0000002843780341.png) 
 
 | orangered  | #ff4500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/hgxGaphxSnKXEBsqKSrGdQ/zh-cn_image_0000002815740552.png) 
 
 | orchid  | #da70d6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/hI5dFz9nRVeXhnSMR-tdyA/zh-cn_image_0000002815580582.png) 
 
 | palegoldenrod  | #eee8aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/vN_FU3RnSNacLomOh6bJRw/zh-cn_image_0000002843860323.png) 
 
 | palegreen  | #98fb98  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/xVFee9d-SQaJNyNSmN-qag/zh-cn_image_0000002843780343.png) 
 
 | paleturquoise  | #afeeee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/52SwUiLpTe-fg0FS0jNjxw/zh-cn_image_0000002815740554.png) 
 
 | palevioletred  | #db7093  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/gJX_chT_Q3uAHn44WhJdkw/zh-cn_image_0000002815580584.png) 
 
 | papayawhip  | #ffefd5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/FSTQc-MqRv6u4M4_aDx5dg/zh-cn_image_0000002843860325.png) 
 
 | peachpuff  | #ffdab9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/pANcMB7FQmCRo4_qOINF1g/zh-cn_image_0000002843780345.png) 
 
 | peru  | #cd853f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/E_DeVpA7QZmChgRRWz5log/zh-cn_image_0000002815740556.png) 
 
 | pink  | #ffc0cb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/su5yAlsfQhOJ7otnl51KHQ/zh-cn_image_0000002815580586.png) 
 
 | plum  | #dda0dd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/fGizugE3R3eEmLu9SmJAnQ/zh-cn_image_0000002843860327.png) 
 
 | powderblue  | #b0e0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/C6eD_aE5RbWC7pERRhbaZA/zh-cn_image_0000002843780347.png) 
 
 | purple  | #800080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/paY7E9-CTby1J7c8Fluu0A/zh-cn_image_0000002815740558.png) 
 
 | rebeccapurple  | #663399  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/OpDZb5MUTD2V06fVxJah8w/zh-cn_image_0000002815580588.png) 
 
 | red  | #ff0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/A4pvqNDkQSWmKve84OSBcg/zh-cn_image_0000002843860329.png) 
 
 | rosybrown  | #bc8f8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/fJh8re8gSyyNXErmT0JGmw/zh-cn_image_0000002843780349.png) 
 
 | royalblue  | #4169e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/lfhAYpMURwid8ByhSSHW5g/zh-cn_image_0000002815740560.png) 
 
 | saddlebrown  | #8b4513  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/DSHuQwYQSDWWtyA2JDh8Qw/zh-cn_image_0000002815580590.png) 
 
 | salmon  | #fa8072  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/VtmikaJ2QC6ZQUC3EQn2FA/zh-cn_image_0000002843860331.png) 
 
 | sandybrown  | #f4a460  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/GeXY8WAMT0mbnGeSnYKP7Q/zh-cn_image_0000002843780351.png) 
 
 | seagreen  | #2e8b57  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/VJwN-B-TTlm3hBEoipY2Wg/zh-cn_image_0000002815740562.png) 
 
 | seashell  | #fff5ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/1rY02b5bQqi9E3VRzDU1Jw/zh-cn_image_0000002815580592.png) 
 
 | sienna  | #a0522d  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/61X91fuoRhyzb7h7oblGJg/zh-cn_image_0000002843860333.png) 
 
 | silver  | #c0c0c0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/uXFoRP5LS4SPQqZgOeyvwg/zh-cn_image_0000002843780353.png) 
 
 | skyblue  | #87ceeb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/nd64ZUKCTYqVxjtWnySJPA/zh-cn_image_0000002815740564.png) 
 
 | slateblue  | #6a5acd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/zPfbsNPtS9GIpvhYod5geQ/zh-cn_image_0000002815580594.png) 
 
 | slategray  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/n1wDMQk3Tmmay65yGR6sZQ/zh-cn_image_0000002843860335.png) 
 
 | slategrey  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/g5iDA_U1THe74N5ifl2n-g/zh-cn_image_0000002843780355.png) 
 
 | snow  | #fffafa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/PcJS7vrFQhedlZgJ5PcOdQ/zh-cn_image_0000002815740566.png) 
 
 | springgreen  | #00ff7f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/C9MiW15BQPO-zVXfLfQdVg/zh-cn_image_0000002815580596.png) 
 
 | steelblue  | #4682b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/5JsK5XG6TOOVN2Il_1I6HQ/zh-cn_image_0000002843860337.png) 
 
 | tan  | #d2b48c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/dKcOcGHlT3-RzFvLVgO1JA/zh-cn_image_0000002843780357.png) 
 
 | teal  | #008080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/h64Bh6lBQLK3WpnT8nAJGQ/zh-cn_image_0000002815740568.png) 
 
 | thistle  | #d8bfd8  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/NT-Wz3ELTYOBCmIPn6bcYw/zh-cn_image_0000002815580598.png) 
 
 | tomato  | #ff6347  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/pbOz-9HuQIenUiUwGuWTrA/zh-cn_image_0000002843860339.png) 
 
 | turquoise  | #40e0d0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/9S-M_Wz0TXaaQ7sM5JR-Tg/zh-cn_image_0000002843780359.png) 
 
 | violet  | #ee82ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/Zkys-SkfQouDqUIsXuVlrA/zh-cn_image_0000002815740570.png) 
 
 | wheat  | #f5deb3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/aUTpodecSZqayAjlNf3BTw/zh-cn_image_0000002815580600.png) 
 
 | white  | #ffffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/jTJ_ZAr6QNSKZiVO2Sg21Q/zh-cn_image_0000002843860341.png) 
 
 | whitesmoke  | #f5f5f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/-8CqPXoqQLGE8b5TXc13cA/zh-cn_image_0000002843780361.png) 
 
 | yellow  | #ffff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/3l1Ztoa_QuOGxDUcCqFYaw/zh-cn_image_0000002815740572.png) 
 
 | yellowgreen  | #9acd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/vWhm69vaQ9-0zy7w67gAAw/zh-cn_image_0000002815580602.png)
