[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-devicesecuritykit-b031)

[]()[]()  
# Device Security Kit
 
 


 | 操作  | 旧版本  | 新版本  | d.ts文件 
  
 | 权限变更  | 
类名：trustedAppService；
 
API声明：function getCurrentSecureLocation(timeout: number, priority: LocatingPriority): Promise<SecureLocation>;
 
差异内容：ohos.permission.APPROXIMATELY_LOCATION
   | 
类名：trustedAppService；
 
API声明：function getCurrentSecureLocation(timeout: number, priority: LocatingPriority): Promise<SecureLocation>;
 
差异内容：ohos.permission.LOCATION and ohos.permission.APPROXIMATELY_LOCATION
   | api/@hms.security.trustedAppService.d.ts
