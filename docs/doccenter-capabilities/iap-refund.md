[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/iap-refund)

[]()[]()   
# 退款
   
    
当[用户申请退款](#用户申请退款)时，对于非游戏类应用，开发者可以在[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)上审核退款订单，实现用户的退款。
    
     ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/2ptmvZpBTFi0nOuB1tdz-Q/note_3.0-zh-cn.png)      
      
       
-         
退款只能由用户发起，具体参见[用户申请退款](#用户申请退款)。
       
       
-         
对于游戏类应用，[用户申请退款](#用户申请退款)后，由华为游戏运营人员审核退款，开发者可跳过此章节。
       
      
     
    
    
     []()[]()     
#### 开发者审核退款订单
     
开发者使用退款管理功能，需要拥有至少一个具备退款权限的角色：账号持有者、管理员、App管理员、财务。具体可查看[添加成员账号](https://developer.huawei.com/consumer/cn/doc/app/team-account-guide-0000002735960448#section1674403322314)。
     
添加完账号后，开发者可按照以下步骤审核用户的退款订单：
     
      
-        
开发者登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，点击“应用管理”，在左上角应用卡片处选择待处理退款订单的应用。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/yKzn7oICSNaPf9CojHdpjA/zh-cn_image_0000002815579044.png)
      
      
-        
在“推广运营”页签下，点击“产品运营 > 退款管理”，查看用户提交的退款申请，处理退款订单。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/hk4jEFwGTN-cp4lK0RH8Kg/zh-cn_image_0000002843858787.png)
      
      
-        
审核或查询退款订单。
       
同意退款：如果开发者同意退款，可在“退款金额”下输入可退款金额，点击“同意”。在弹窗中点击“确认”，即可完成退款。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/ZoXS5zP0T1ao5Yc1Lp10iQ/zh-cn_image_0000002843778807.png)
       
驳回退款：开发者不同意退款，可点击“驳回”，输入驳回原因，点击“确认”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/H5157phaRPeumiCYNfrCXw/zh-cn_image_0000002815739016.png)
       
退款详情页面审核退款：开发者也可以在退款详情页面审核退款，输入退款金额后选择“同意”或“驳回”，点击提交，完成审核。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/Zh2CLa10Snu1EENcpmpNlw/zh-cn_image_0000002815579046.png)
       
查询退款订单：点击“已完成”页签，开发者可以按退款单的“申请时间”由新到旧或者由旧到新的排序，展示已处理的退款单。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/nDUXk2OUTjm36Arji3TrGg/zh-cn_image_0000002843858789.png)
       
退款订单状态如下：
       
        
                   
            | 序号            | 退款订单状态            | 说明          
                            
            | 1            | 申请已拒绝            | 开发者驳回退款订单。          
          
            | 2            | 申请已通过            | 开发者同意退款订单。          
          
            | 3            | 退款成功            | 开发者同意退款，且华为操作退款成功。          
          
            | 4            | 退款失败            | 开发者同意退款，且华为操作退款失败。          
          
            | 5            | 超期未处理            | 开发者未按规定时间处理退款订单时，退款订单由华为运营进行审核。          
                 
       
      
     
    
    
     []()[]()     
#### 用户申请退款
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/0V0i_ughQ4-hn6mlfLRW-w/note_3.0-zh-cn.png)       
       
        
-          
生态应用订单退款最低系统版本要求为6.16.10（检查版本可参考以下路径“系统设置-华为账号-付款与账单-更多设置-关于”）。
        
        
-          
退款申请后到退款完成非实时，一般从发起申请退款到完成需要7个工作日左右。
        
       
      
     
     
若用户购买应用内数字商品后需要申请退款，可选择某笔订单后根据页面指引，提交退款信息。开发者审核完成后，用户可收到退款金额。
     
用户可按照以下步骤申请订单退款：
     
      
-        
在“手机设置 > 华为账号 > 付款与账单 > 购买记录”中点击待退款的订单，跳转至详情页面，点击“对订单有疑问”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/WRINUdPTTmqC2PLO2lswLQ/zh-cn_image_0000002843778809.png)![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/4vfiZVrGTwGupR-J-zMhBQ/zh-cn_image_0000002815739018.png)
      
      
-        
在“对订单有疑问”页面，点击“申请退款”，选择退款原因后，提交退款申请，提交后等待应用审核。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/DDZbqL2zQVmg132ELDo3zg/zh-cn_image_0000002815579048.png)![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/YtOqSg7zTl-2Qdazhs8Nxg/zh-cn_image_0000002843858791.png)
       
用户提交退款后，可点击“查看退款记录”，在“退款记录”查看所有退款订单的退款状态。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/Fad9NG-kQ6i3YYaCualuOA/zh-cn_image_0000002843778811.png)![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/BnAAJev9S8y5ktqm6lOSOw/zh-cn_image_0000002815739020.png)
      
     
    
    
     []()[]()     
#### 应用内接入退款入口
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/nteQHtYsSTWw-K1xeWuFXg/note_3.0-zh-cn.png)       
       
        
-          
仅支持非游戏类应用接入。
        
        
-          
该退款入口仅支持应用本身所产生的订单的退款。
        
       
      
     
     
拉起退款
     
用户发起退款后，应用客户端向IAP Kit发送[createRefundRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/iap-iap#iapcreaterefundrequest)请求拉起退款页面，请求中需携带待退款的订单号（purchaseOrderId）。
     
代码示例
     
```TypeScript
import { iap } from '@kit.IAPKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import Logger from '../common/Logger';
// ...
  /**
   * 拉起退款界面
   */
  async createRefundRequest() {
    if (!this.purchaseOrderId) {
      Logger.error(TAG, `Failed to create refund request. Error params`);
      return;
    }
    const context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    await iap.createRefundRequest(context, this.purchaseOrderId).then(() => {
      // 退款成功
      Logger.info(TAG, 'Succeeded in create refund request.');
      // ...
    }).catch((err: BusinessError) => {
      // 退款失败
      Logger.error(TAG, `Failed to create refund request. Code is ${err.code}, message is ${err.message}`);
      // ...
    });
  }
```
