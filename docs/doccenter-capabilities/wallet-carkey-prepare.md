[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-prepare)

[]()[]()   
# 开发准备
   
    
     []()[]()     
#### 准备图片素材
     
      
               
          | 项目          | 尺寸规范          | 示例        
                      
          | 卡面logo          | 128×128px，背景要求透明，底图要求128px直径白色圆形，logo居于中心位置。          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/-0KBDcndR7e_2pG-LR60qA/zh-cn_image_0000002806146656.png)        
        
          | 卡面背景          | 1312×820px，方形直角，请勿切圆角，图片的边框不要有白边。          | 见卡面logo的示例        
        
          | 卡面（logo+背景）          | 将卡面logo和卡面背景按照示例进行组合。1312×820px，方形直角，请勿切圆角，图片的边框不要有白边；logo居于背景左上角，与背景左边和上边间距均为96px。          | 见卡面logo的示例        
        
          | 添加入口          | 尺寸要求256×256px，背景要求白色，方形直角，请勿切圆角，logo居于中心位置。          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/9cA_MMjuTMCWpt2mTcFrqA/zh-cn_image_0000002834386417.png)        
        
          | 车主App logo          | 特殊情况下（比如春节等节日、重大宣传目的等）车主App logo会附加宣传元素，请提供不附带宣传元素的原始的logo图片。          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/TzGc7kjdRiCzeepPaacKZA/zh-cn_image_0000002805986728.png)        
             
     
    
    
     []()[]()     
#### 准备配置和联调信息
     
下载并填写[准备配置和联调信息checklist](https://gitcode.com/HarmonyOS_Samples/wallet-kit-for-harmony-os_demo)。
    
    
     []()[]()     
#### 创建Wallet Kit服务
     
在创建Wallet Kit服务前，需要先创建企业项目与应用，参考[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)完成基本准备工作和指纹配置。
     
如果已经在HarmonyOS 5.0之前版本接入过ICCE车钥匙，可以跳过当前部分，直接复用已有的Wallet Kit服务。
     
      
-        
登录[AGC](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html#/)，点击“开发与服务”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/2tqEUO_XTzaO7eACsVRUMA/zh-cn_image_0000002834466411.png)
      
      
-        
选择车主App所在的项目。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/s-1j1O7VR7ax1A3NF7V_6A/zh-cn_image_0000002806146658.png)
      
      
-        
选择车主App对应的HarmonyOS应用，将会展示如下应用信息，其中Client ID和Client Secret会用于DK服务器向华为钱包服务器发起https请求时[获取AccessToken](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-public#获取accesstoken)。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/KFiwnuYQQ2i7B3hFja431w/zh-cn_image_0000002834386419.png)
      
      
-        
选择“开放能力管理”，找到“华为钱包”，勾选并保存。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/V58uu-FCRj6NWxN7gw1V1g/zh-cn_image_0000002805986730.png)
      
      
-        
在车主App应用界面左侧的功能菜单中选择“钱包服务”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/LjkisOSRSkWUiF2BUiG5HA/zh-cn_image_0000002834466413.png)
      
      
-        
点击“申请服务”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/QJnqnET_RZ-Eqt6WAEDWUg/zh-cn_image_0000002806146660.png)
      
      
-        
选择“产品接入华为钱包服务”，然后点击“点击申请”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/jRvWX8P_T8206LnI-YAkdw/zh-cn_image_0000002834386421.png)
      
      
-        
选择接入版本，点击“老版本”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/t1nQMQICRD-fVixHzYmv9g/zh-cn_image_0000002805986732.png)
      
      
-        
配置Wallet Kit服务参数。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/tvmsd7ulSdOki6Aa9-N6zA/zh-cn_image_0000002834466415.png)
       
        
                   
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
      
     
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/ZCT_lYJnQ_O1zi4cNA2JZA/zh-cn_image_0000002806146662.png)
     
      
               
          | 参数          | 说明        
                      
          | 是否支持跨设备移动同步          | 固定选择“是”。        
        
          | 是否开通NFC能力          | 固定选择“是”。
