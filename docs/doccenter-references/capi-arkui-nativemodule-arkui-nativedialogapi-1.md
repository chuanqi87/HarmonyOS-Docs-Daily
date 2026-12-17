[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialogapi-1)

[]()[]()   
# ArkUI_NativeDialogAPI_1
   
    
```c
typedef struct {...} ArkUI_NativeDialogAPI_1
```
    
     []()[]()     
#### 概述
     
ArkUI提供的Native侧自定义弹窗接口集合。
     
起始版本： 12
     
相关模块： [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule)
     
所在头文件： [native_dialog.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-dialog-h)
    
    
     []()[]()     
#### 汇总
    
    
     []()[]()     
#### [h2]成员函数
     
      
               
          | 名称          | 描述        
                      
          | [ArkUI_NativeDialogHandle (*create)()](#create)          | 创建自定义弹窗并返回指向自定义弹窗的指针。        
        
          | [void (*dispose)(ArkUI_NativeDialogHandle handle)](#dispose)          | 销毁自定义弹窗。        
        
          | [int32_t (*setContent)(ArkUI_NativeDialogHandle handle, ArkUI_NodeHandle content)](#setcontent)          | 挂载自定义弹窗内容。        
        
          | [int32_t (*removeContent)(ArkUI_NativeDialogHandle handle)](#removecontent)          | 卸载自定义弹窗内容。        
        
          | [int32_t (*setContentAlignment)(ArkUI_NativeDialogHandle handle, int32_t alignment, float offsetX, float offsetY)](#setcontentalignment)          | 设置自定义弹窗对齐方式。        
        
          | [int32_t (*resetContentAlignment)(ArkUI_NativeDialogHandle handle)](#resetcontentalignment)          | 重置setContentAlignment方法设置的属性，使用系统默认的对齐方式。        
        
          | [int32_t (*setModalMode)(ArkUI_NativeDialogHandle handle, bool isModal)](#setmodalmode)          | 设置自定义弹窗是否开启模态窗口模式。        
        
          | [int32_t (*setAutoCancel)(ArkUI_NativeDialogHandle handle, bool autoCancel)](#setautocancel)          | 设置自定义弹窗是否允许通过点击遮罩层退出。        
        
          | [int32_t (*setMask)(ArkUI_NativeDialogHandle handle, uint32_t maskColor, const ArkUI_Rect* maskRect)](#setmask)          | 设置自定义弹窗遮罩属性。        
        
          | [int32_t (*setBackgroundColor)(ArkUI_NativeDialogHandle handle, uint32_t backgroundColor)](#setbackgroundcolor)          | 设置弹窗背景色。        
        
          | [int32_t (*setCornerRadius)(ArkUI_NativeDialogHandle handle, float topLeft, float topRight,float bottomLeft, float bottomRight)](#setcornerradius)          | 设置弹窗背板圆角半径。        
        
          | [int32_t (*setGridColumnCount)(ArkUI_NativeDialogHandle handle, int32_t gridCount)](#setgridcolumncount)          | 设置弹窗宽度占栅格宽度的个数。        
        
          | [int32_t (*enableCustomStyle)(ArkUI_NativeDialogHandle handle, bool enableCustomStyle)](#enablecustomstyle)          | 弹窗容器样式是否可以自定义。        
        
          | [int32_t (*enableCustomAnimation)(ArkUI_NativeDialogHandle handle, bool enableCustomAnimation)](#enablecustomanimation)          | 弹窗容器是否使用自定义弹窗动画。        
        
          | [int32_t (*registerOnWillDismiss)(ArkUI_NativeDialogHandle handle, ArkUI_OnWillDismissEvent eventHandler)](#registeronwilldismiss)          | 当触发系统定义的返回操作、键盘ESC关闭交互操作时，如果注册了该回调函数，弹窗不会立即关闭，而是由用户决定是否关闭。        
        
          | [int32_t (*show)(ArkUI_NativeDialogHandle handle, bool showInSubWindow)](#show)          | 显示自定义弹窗。        
        
          | [int32_t (*close)(ArkUI_NativeDialogHandle handle)](#close)          | 关闭自定义弹窗，如已关闭，则不生效。该接口后台执行是异步的，在关闭动画执行完成后弹窗节点才会下树。如需关闭后再次打开弹窗，请在延迟300ms以后再执行。        
        
          | [int32_t (*registerOnWillDismissWithUserData)(ArkUI_NativeDialogHandle handle, void* userData, void (*callback)(ArkUI_DialogDismissEvent* event))](#registeronwilldismisswithuserdata)          | 注册系统关闭自定义弹窗的监听事件。        
             
     
    
    
     []()[]()     
#### 成员函数说明
    
    
     []()[]()     
#### [h2]create()
     
```c
ArkUI_NativeDialogHandle (*create)()
```
     
描述：
     
创建自定义弹窗并返回指向自定义弹窗的指针。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/USLX8JblQuerL2kgm-tMgQ/note_3.0-zh-cn.png)       
       
create方法需要在调用[show](#show)方法之前调用。
      
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h)          | 返回指向自定义弹窗的指针，如果创建失败，则返回空指针。        
             
     
    
    
     []()[]()     
#### [h2]dispose()
     
```c
void (*dispose)(ArkUI_NativeDialogHandle handle)
```
     
描述：
     
销毁自定义弹窗。与[create](#create)配对使用，用于释放create创建的弹窗资源。调用后handle会被释放，不能再继续使用该handle，如需再次使用弹窗，需要重新调用[create](#create)创建。
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
             
     
    
    
     []()[]()     
#### [h2]setContent()
     
```c
int32_t (*setContent)(ArkUI_NativeDialogHandle handle, ArkUI_NodeHandle content)
```
     
描述：
     
挂载自定义弹窗内容。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/swNDN9fITY-o0d0aVtNfyA/note_3.0-zh-cn.png)       
       
setContent方法需要在调用[show](#show)方法之前调用。
      
     
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
        
          | [ArkUI_NodeHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) content          | 弹窗内容根节点指针。        
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]removeContent()
     
```c
int32_t (*removeContent)(ArkUI_NativeDialogHandle handle)
```
     
描述：
     
卸载自定义弹窗内容。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/jFRvS9g_SLKem0J7yZ0-qA/note_3.0-zh-cn.png)       
       
removeContent方法需要在调用[show](#show)方法之前调用。
      
     
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]setContentAlignment()
     
```c
int32_t (*setContentAlignment)(ArkUI_NativeDialogHandle handle, int32_t alignment, float offsetX, float offsetY)
```
     
描述：
     
设置自定义弹窗对齐方式。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/ztRNNHu0QIGyUYXdT7ZCcg/note_3.0-zh-cn.png)       
       
setContentAlignment方法需要在调用[show](#show)方法之前调用。
      
     
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
        
          | int32_t alignment          | 对齐方式，参数类型[ArkUI_Alignment](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-layout-h#arkui_alignment)。        
        
          | float offsetX          | 弹窗的水平偏移量，浮点型，单位：vp。        
        
          | float offsetY          | 弹窗的垂直偏移量，浮点型，单位：vp。        
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]resetContentAlignment()
     
```c
int32_t (*resetContentAlignment)(ArkUI_NativeDialogHandle handle)
```
     
描述：
     
重置setContentAlignment方法设置的属性，使用系统默认的对齐方式，默认值：ARKUI_ALIGNMENT_TOP_START，参考[ArkUI_Alignment](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-layout-h#arkui_alignment)。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/urMNDQeFQvisLMhuMTVA1A/note_3.0-zh-cn.png)       
       
resetContentAlignment方法需要在调用[show](#show)方法之前调用。
      
     
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]setModalMode()
     
```c
int32_t (*setModalMode)(ArkUI_NativeDialogHandle handle, bool isModal)
```
     
描述：
     
设置自定义弹窗是否开启模态窗口模式。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/MfTIOJvLRRCOZWHUySwLpg/note_3.0-zh-cn.png)       
       
setModalMode方法需要在调用[show](#show)方法之前调用。
      
     
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
        
          | bool isModal          | 设置是否开启模态窗口。模态窗口有遮罩层，非模态窗口无遮罩层。true表示开启模态窗口，false表示不开启模态窗口。        
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]setAutoCancel()
     
```c
int32_t (*setAutoCancel)(ArkUI_NativeDialogHandle handle, bool autoCancel)
```
     
描述：
     
设置自定义弹窗是否允许通过点击遮罩层退出。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/tV-bzIZvQcOq-8u6ItJA9g/note_3.0-zh-cn.png)       
       
setAutoCancel方法需要在调用[show](#show)方法之前调用。
      
     
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
        
          | bool autoCancel          | 设置是否允许通过点击遮罩层退出。true表示允许关闭弹窗，false表示不允许关闭弹窗。        
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]setMask()
     
```c
int32_t (*setMask)(ArkUI_NativeDialogHandle handle, uint32_t maskColor, const ArkUI_Rect* maskRect)
```
     
描述：
     
设置自定义弹窗遮罩属性。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/z99L-F5AR3WMrIqG5dNePw/note_3.0-zh-cn.png)       
       
setMask方法需要在调用[show](#show)方法之前调用。
      
     
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
        
          | uint32_t maskColor          | 设置遮罩颜色，0xARGB格式。        
        
          | const [ArkUI_Rect](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-rect)* maskRect          | 遮罩层区域范围的指针，遮罩层区域内的事件不透传，在遮罩层区域外的事件透传。参数类型[ArkUI_Rect](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-rect)。        
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]setBackgroundColor()
     
```c
int32_t (*setBackgroundColor)(ArkUI_NativeDialogHandle handle, uint32_t backgroundColor)
```
     
描述：
     
设置弹窗背景色。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/p2FdRpfvRB6aBmTRAx1KPg/note_3.0-zh-cn.png)       
       
setBackgroundColor方法需要在调用[show](#show)方法之前调用。
      
     
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
        
          | uint32_t backgroundColor          | 设置弹窗背景颜色，0xARGB格式。        
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]setCornerRadius()
     
```c
int32_t (*setCornerRadius)(ArkUI_NativeDialogHandle handle, float topLeft, float topRight, float bottomLeft, float bottomRight)
```
     
描述：
     
设置弹窗背板圆角半径。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/SJwhY3XTRLyqYiV-gaXVYA/note_3.0-zh-cn.png)       
       
setCornerRadius方法需要在调用[show](#show)方法之前调用。
      
     
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
        
          | float topLeft          | 设置弹窗背板左上角圆角半径，单位：vp。默认值：从API version 12开始，为32vp。API version 11及之前版本，为24vp。        
        
          | float topRight          | 设置弹窗背板右上角圆角半径，单位：vp。默认值：从API version 12开始，为32vp。API version 11及之前版本，为24vp。        
        
          | float bottomLeft          | 设置弹窗背板左下角圆角半径，单位：vp。默认值：从API version 12开始，为32vp。API version 11及之前版本，为24vp。        
        
          | float bottomRight          | 设置弹窗背板右下角圆角半径，单位：vp。默认值：从API version 12开始，为32vp。API version 11及之前版本，为24vp。        
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]setGridColumnCount()
     
```c
int32_t (*setGridColumnCount)(ArkUI_NativeDialogHandle handle, int32_t gridCount)
```
     
描述：
     
设置弹窗宽度占栅格宽度的个数。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/WF_txeDWRRiqBc6Gp7YhZg/note_3.0-zh-cn.png)       
       
setGridColumnCount方法需要在调用[show](#show)方法之前调用。
      
     
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
        
          | int32_t gridCount          |           
默认为按照窗口大小自适应，最大栅格数为[系统最大栅格数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-grid-layout#布局的总列数)。
          
取值范围：大于等于0的整数。
                 
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]enableCustomStyle()
     
```c
int32_t (*enableCustomStyle)(ArkUI_NativeDialogHandle handle, bool enableCustomStyle)
```
     
描述：
     
弹窗容器样式是否可以自定义。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/YeQsLcUKRZGOw5kpxHW2_w/note_3.0-zh-cn.png)       
       
enableCustomStyle方法需要在调用[show](#show)方法之前调用。
      
     
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
        
          | bool enableCustomStyle          |           
弹窗容器样式是否可以自定义。
          
默认值：false
          
true：弹窗容器样式可以自定义，宽度自适应子节点，圆角为0，弹窗背景色透明；false：弹窗容器样式不能自定义，高度自适应子节点，宽度由栅格系统定义，圆角半径24vp，PC/2in1设备避让屏幕边缘以及窗口标题栏。
                 
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]enableCustomAnimation()
     
```c
int32_t (*enableCustomAnimation)(ArkUI_NativeDialogHandle handle, bool enableCustomAnimation)
```
     
描述：
     
弹窗容器是否使用自定义弹窗动画。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/NEVP6Uh_S02g3AtLOEIKqw/note_3.0-zh-cn.png)       
       
enableCustomAnimation方法需要在调用[show](#show)方法之前调用。
      
     
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
        
          | bool enableCustomAnimation          | 是否使用自定义弹窗动画。true：使用自定义动画，关闭系统默认动画；false：使用系统默认动画。默认值：false。        
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]registerOnWillDismiss()
     
```c
int32_t (*registerOnWillDismiss)(ArkUI_NativeDialogHandle handle, ArkUI_OnWillDismissEvent eventHandler)
```
     
描述：
     
当触发系统定义的返回操作、键盘ESC关闭交互操作时，如果注册了该回调函数，弹窗不会立即关闭，而是由用户决定是否关闭。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/ruD3-qjdR9K6JO6XEj6HgQ/note_3.0-zh-cn.png)       
       
registerOnWillDismiss方法需要在调用[show](#show)方法之前调用。
      
     
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
        
          | [ArkUI_OnWillDismissEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-dialog-h#arkui_onwilldismissevent) eventHandler          | 弹窗关闭的回调函数。        
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]show()
     
```c
int32_t (*show)(ArkUI_NativeDialogHandle handle, bool showInSubWindow)
```
     
描述：
     
显示自定义弹窗。
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
        
          | bool showInSubWindow          | 设置是否在子窗口显示弹窗。true表示在子窗口显示弹窗，false表示在主窗口显示弹窗。默认值：false。        
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]close()
     
```c
int32_t (*close)(ArkUI_NativeDialogHandle handle)
```
     
描述：
     
关闭自定义弹窗。该接口后台执行是异步的，在关闭动画执行完成后弹窗节点才会下树。如果弹窗已关闭，调用该接口不会再执行关闭操作。如需关闭后再次打开弹窗，请在延迟300ms以后再执行。
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。此时仅表示关闭指令下发成功，不代表弹窗完全关闭。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
                 
             
     
    
    
     []()[]()     
#### [h2]registerOnWillDismissWithUserData()
     
```c
int32_t (*registerOnWillDismissWithUserData)(ArkUI_NativeDialogHandle handle, void* userData, void (*callback)(ArkUI_DialogDismissEvent* event))
```
     
描述：
     
注册系统关闭自定义弹窗的监听事件。与[registerOnWillDismiss](#registeronwilldismiss)的差异：本方法使用void* userData和回调函数指针（回调入参为ArkUI_DialogDismissEvent，可通过OH_ArkUI_DialogDismissEvent_SetShouldBlockDismiss设置是否拦截关闭），适用于需要携带自定义数据指针的场景；registerOnWillDismiss使用ArkUI_OnWillDismissEvent类型的事件处理器，通过回调返回值决定是否拦截关闭。
     
参数：
     
      
               
          | 参数项          | 描述        
                      
          | [ArkUI_NativeDialogHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativedialog8h) handle          | 指向自定义弹窗控制器的指针。        
        
          | void* userData          | 用户自定义数据指针。        
        
          | void (*callback)(ArkUI_DialogDismissEvent* event)          |           
监听自定义弹窗关闭的回调事件。
          
- event: 回调函数的入参，捕获关闭原因。
                 
             
     
     
返回：
     
      
               
          | 类型          | 说明        
                      
          | int32_t          |           
错误码。
          
[ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 成功。
          
[ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) 函数参数异常。
