[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-codegenie)

[]()[]()   
# 工具概述
   
    
     ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/6w2yzXqkSV2cRF4DdSK9Iw/note_3.0-zh-cn.png)      
      
DevEco Studio内置的AI Coding插件已升级为[DevEco Code插件](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-overview)，CodeGenie插件已下架。详情参见[AI辅助编程工具CodeGenie下架公告](https://developer.huawei.com/consumer/cn/notice/detail/?id=9002212769773009004)。
     
    
    
DevEco CodeGenie是DevEco Studio AI辅助编程工具，支持智能问答、代码生成、页面生成、万能卡片生成、单元测试用例生成、代码智能解读、编译报错智能分析、智慧调优、应用UI生成、意图装饰器生成、小艺智能体创建、自定义Agent等能力，帮助开发者更高效地开发应用。
    
     []()[]()     
#### 使用方式
     
在DevEco Studio右侧边栏点击CodeGenie，26.0.0 Beta1之前版本，可直接进入CodeGenie问答界面；从26.0.0 Beta1版本开始，进入CodeGenie后界面如下图显示，点击View Installation Guide可查看DevEco Code的具体操作指导，点击Continue with CodeGenie可进入CodeGenie问答界面。
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/zLk90-WxRgeN-qgkw3-tdw/zh-cn_image_0000002821743837.png)
     
进入CodeGenie问答界面后，若未登录点击Sign in，跳转至华为账号登录页面。授权登录完成后返回DevEco Studio，提示登录成功后点击Agree，同意隐私安全政策及使用条款后开始体验。
     
若需使用最新版本的CodeGenie，可通过[下载中心](https://developer.huawei.com/consumer/cn/download/deveco-codegenie)获取并使用相关功能，具体请参考[插件获取及安装](#section18337533718)。
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/qkeYLjmvSU2NaN0KEAxI7A/zh-cn_image_0000002792863936.png)
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/1PezxAjZTNKSrePN3e72ww/note_3.0-zh-cn.png)       
       
        
- 若已经安装DevEco Code，打开CodeGenie后直接进入CodeGenie问答界面。
        
- 支持通过快捷键Alt/Option+U，进入或隐藏CodeGenie问答界面。
       
      
     
    
    
     []()[]()     
#### 插件获取及安装
    
    
若在历史版本的DevEco Studio中使用最新版本的CodeGenie，可通过[下载中心](https://developer.huawei.com/consumer/cn/download/deveco-codegenie)获取最新的CodeGenie插件版本，并根据下载中心页面工具完整性指导进行完整性校验。插件安装包的存放路径不能包含中文字符。
    
下载完成后，插件安装包无需解压，依照下方步骤进行安装：
    
     
- 在DevEco Studio菜单栏，点击File > Settings（macOS为DevEco Studio > Preferences/Settings）> Plugins，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/Iz_f165PS5S04Wv7NLAucA/zh-cn_image_0000002793023888.png) > Install Plugin from Disk…安装本地插件。      
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/kGEOu_r-T0CpJxUJzeMGpg/zh-cn_image_0000002821743835.png)

     
- 在弹出的文件选择窗口中，选择未解压的插件包的存放位置，点击OK确认安装插件。      
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/S-RWiYfxQ2ijICn7tqBdtA/zh-cn_image_0000002792863934.png)

     
- 点击Restart IDE，重新启动DevEco Studio。      
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/sVFRoN2IQ7a9ZO9pBztdMw/zh-cn_image_0000002821823841.png)

     
- 在DevEco Studio右侧边栏点击CodeGenie，完成登录并开始体验。
    
    
     ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/V9cJ2guHQ8KYZuC6_Hw1hQ/note_3.0-zh-cn.png)      
      
进入File > Settings（macOS为DevEco Studio > Preferences/Settings） > CodeGenie > General页面，勾选Auto Update，可以自动升级插件配置。
      
若管理台配置的插件可以静默升级，且系统检测到插件需要更新时，插件会自动升级；不勾选时会有弹框提示用户手动升级。若管理台配置的插件不支持静默升级，均有弹框提示用户手动升级。
