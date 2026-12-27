[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-prepare)

[]()[]()   
# 开发准备
   
    
     []()[]()     
#### 准备图片素材
     
      
               
          | 项目          | 尺寸规范          | 示例        
                      
          | 卡面logo          | 128×128px，背景要求透明，底图要求128px直径白色圆形，logo居于中心位置。          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/unb4ROdAQ9uWOCcyi9A3JQ/zh-cn_image_0000002843779085.png)        
        
          | 卡面背景          | 1312×820px，方形直角，请勿切圆角，图片的边框不要有白边。          | 见卡面logo的示例        
        
          | 卡面（logo+背景）          | 将卡面logo和卡面背景按照示例进行组合。1312×820px，方形直角，请勿切圆角，图片的边框不要有白边；logo居于背景左上角，与背景左边和上边间距均为96px。          | 见卡面logo的示例        
        
          | 添加入口          | 尺寸要求256×256px，背景要求白色，方形直角，请勿切圆角，logo居于中心位置。          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/p-_pNAhuSkaOT9RYN1bIWg/zh-cn_image_0000002815739294.png)        
        
          | 车主App logo          | 特殊情况下（比如春节等节日、重大宣传目的等）车主App logo会附加宣传元素，请提供不附带宣传元素的原始的logo图片。          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/WoB6DLJITfa6H_q5hRJAhg/zh-cn_image_0000002815579324.png)        
             
     
    
    
     []()[]()     
#### 准备配置和联调信息
     
下载并填写[准备配置和联调信息checklist](https://gitcode.com/HarmonyOS_Samples/wallet-kit-for-harmony-os_demo)。
    
    
     []()[]()     
#### 创建Wallet Kit服务
     
在创建Wallet Kit服务前，需要先创建企业项目与应用，参考[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)完成基本准备工作和指纹配置。
     
如果已经在HarmonyOS 5.0之前版本接入过ICCE车钥匙，可以跳过当前部分，直接复用已有的Wallet Kit服务。
     
      
-        
登录[AGC](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html#/)，点击“开发与服务”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/IcTY6JCGRiu0MVtcSqIZ3w/zh-cn_image_0000002843859067.png)
      
      
-        
选择车主App所在的项目。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/vHKnNctJQB2EkoDz7MOwwg/zh-cn_image_0000002843779087.png)
      
      
-        
选择车主App对应的HarmonyOS应用，将会展示如下应用信息，其中Client ID和Client Secret会用于DK服务器向华为钱包服务器发起https请求时[获取AccessToken](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-public#获取accesstoken)。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/LdxJTaeKTp-JGybrhpb-ew/zh-cn_image_0000002815739296.png)
      
      
-        
选择“开放能力管理”，找到“华为钱包”，勾选并保存。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/69RClsQ6RiS4Rph1V6brIg/zh-cn_image_0000002815579326.png)
      
      
-        
在车主App应用界面左侧的功能菜单中选择“钱包服务”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/tRK8TS3-T36HcR-BvavirA/zh-cn_image_0000002843859069.png)
      
      
-        
点击“申请服务”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/FAdDiB5cR06yo7FVnyn19Q/zh-cn_image_0000002843779089.png)
      
      
-        
选择“产品接入华为钱包服务”，然后点击“点击申请”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/f3iV_1hJQU6Npdtc_2LaAA/zh-cn_image_0000002815739298.png)
      
      
-        
选择接入版本，点击“老版本”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/WkTB2RWWTuyJQZz27rgnOw/zh-cn_image_0000002815579328.png)
      
      
-        
配置Wallet Kit服务参数。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/F7PiHBF5SLajZ4UR7ymFtQ/zh-cn_image_0000002843859071.png)
       
        
                   
            | 参数            | 说明          
                            
            | 服务类型            | 固定选择“钥匙”。          
          
            | 服务项目            | 固定选择“ICCE车钥匙”。          
          
            | 服务名称            |             
建议使用品牌+车钥匙+环境名称，例如：
            
XX车钥匙-生产环境
            
XX车钥匙-测试环境
            
该字段仅用于方便开发者区分自己配置的多个服务。
                     
          
            | 服务号            | 该字段为ICCE车钥匙卡片的发卡机构标识，用于唯一标识发卡机构，钱包可根据此值进行发卡机构的管控。          
          
            | 接入方式            | 固定选择“云端接入”。          
          
            | 回调地址            | 参见[准备配置和联调信息](#准备配置和联调信息)中的“spNfcOperCallBackUrl”。          
          
            | 用户公钥            | 按照“公钥操作步骤指导说明”提供的第一种方式：“网页、短信、Email、App应用内方式生成安全密钥”，使用该方式生成的公钥，并妥善保存公钥和私钥。          
                 
       
      
      
-        
配置NFC参数后，点击“下一步”，最终完成创建。
      
     
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/LNLNepCoSRS00rOKSIVMMg/zh-cn_image_0000002843779091.png)
     
      
               
          | 参数          | 说明        
                      
          | 是否支持跨设备移动同步          | 固定选择“是”。        
        
          | 是否开通NFC能力          | 固定选择“是”。
