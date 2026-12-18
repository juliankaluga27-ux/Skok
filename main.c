typedef void *O;
typedef unsigned long U;
#ifdef __aarch64__
typedef double F;
#else
typedef float F;
#endif
typedef struct {F x,y,w,h;} Rect;
struct Imports {
 O (*cls)(const char*);
 O (*sel)(const char*);
 O (*msg)(O,O);
 O (*allocate)(O,const char*,U);
 int (*method)(O,O,O,const char*);
 void (*reg)(O);
 int (*run)(int,char**,O,O);
#ifndef __aarch64__
 Rect (*stret)(O,O);
#endif
 void *(*dlsym)(void*,const char*);
 O window;
 O web,timer,last; /* Straznik: widok, zegar sprawdzania i ostatnio przekazane nagrody */
 long ticks;
};
extern struct Imports api __attribute__((visibility("hidden")));
#define C(x) api.cls(x)
#define S(x) api.sel(x)
#define M(x,y) api.msg(x,S(y))
#define A(x,y,z) ((O(*)(O,O,O))api.msg)(x,S(y),(O)(z))
#define B(x,y,z,w) ((O(*)(O,O,O,O))api.msg)(x,S(y),(O)(z),(O)(w))
static O str(const char*s){return A(C("NSString"),"stringWithUTF8String:",s);}
typedef signed char Bool;
static Bool can(O o,const char*s){return ((Bool(*)(O,O,O))api.msg)(o,S("respondsToSelector:"),S(s));}
/* Postep zapisuje sie w Documents/skok-postep.json: plik zostaje po aktualizacji
   i widac go w aplikacji Pliki (iOS 11+) oraz w iTunes (iOS 9-10). */
static O docURL(const char*name){
 O urls=((O(*)(O,O,U,U))api.msg)(M(C("NSFileManager"),"defaultManager"),S("URLsForDirectory:inDomains:"),9,1);
 O dir=M(urls,"lastObject");
 return dir?A(dir,"URLByAppendingPathComponent:",str(name)):0;
}
static O saveURL(void){return docURL("skok-postep.json");}
static O readText(O url){return url?((O(*)(O,O,O,U,O))api.msg)(C("NSString"),S("stringWithContentsOfURL:encoding:error:"),url,4,0):0;}
static Bool same(O a,O b){return a&&b&&((Bool(*)(O,O,O))api.msg)(a,S("isEqualToString:"),b);}
/* Straznik (tweak kontroli rodzicielskiej) czyta Documents/straznik-zdarzenia.json
   i odpowiada w Documents/straznik-nagrody.json. */
static void straznikTick(O self,O cmd,O timer){
 O s=readText(docURL("straznik-nagrody.json"));
 if(s&&!same(s,api.last)){
  if(api.last)M(api.last,"release");
  api.last=M(s,"retain");
  O js=A(A(str("window.straznikUpdate&&window.straznikUpdate("),"stringByAppendingString:",s),"stringByAppendingString:",str(")"));
  if(api.web)B(api.web,"evaluateJavaScript:completionHandler:",js,0);
 }
 if(++api.ticks>=8&&api.timer){M(api.timer,"invalidate");api.timer=0;}
}
static void received(O self,O cmd,O controller,O message){
 O body=M(message,"body");
 if(!body||!((Bool(*)(O,O,O))api.msg)(body,S("isKindOfClass:"),C("NSString")))return;
 if(same(M(message,"name"),str("straznik"))){
  O url=docURL("straznik-zdarzenia.json");
  if(!url||!((Bool(*)(O,O,O,Bool,U,O))api.msg)(body,S("writeToURL:atomically:encoding:error:"),url,1,4,0))return;
  if(api.timer){M(api.timer,"invalidate");api.timer=0;}
  if(api.last)M(api.last,"release");
  api.last=readText(docURL("straznik-nagrody.json"));
  if(api.last)M(api.last,"retain");
  api.ticks=0;
  /* Straznik i tak sprawdza plik co 3 sekundy; powiadomienie Darwin przyspiesza reakcje */
  unsigned (*post)(const char*)=api.dlsym?(unsigned(*)(const char*))api.dlsym((void*)-2,"notify_post"):0;
  if(post)post("pl.juliankaluga.straznik/skok");
  api.timer=((O(*)(O,O,double,O,O,O,Bool))api.msg)(C("NSTimer"),S("scheduledTimerWithTimeInterval:target:selector:userInfo:repeats:"),1.0,self,S("straznikTick:"),0,1);
  return;
 }
 O url=saveURL();
 if(!url)return;
 ((Bool(*)(O,O,O,Bool,U,O))api.msg)(body,S("writeToURL:atomically:encoding:error:"),url,1,4,0);
}
static O getWindow(O self,O cmd){return api.window;}
static void setWindow(O self,O cmd,O w){api.window=w;}
static int launch(O self,O cmd,O app,O options){
 O screen=M(C("UIScreen"),"mainScreen");
#ifdef __aarch64__
 Rect r=((Rect(*)(O,O))api.msg)(screen,S("bounds"));
#else
 Rect r=api.stret(screen,S("bounds"));
#endif
 O win=((O(*)(O,O,Rect))api.msg)(M(C("UIWindow"),"alloc"),S("initWithFrame:"),r);
 api.window=win;
 O vc=M(C("UIViewController"),"new");
 O audio=M(C("AVAudioSession"),"sharedInstance");
 /* Playback: dzwieki graja takze przy wlaczonym przelaczniku wyciszenia; 1 = MixWithOthers */
 if(audio)((Bool(*)(O,O,O,U,O))api.msg)(audio,S("setCategory:withOptions:error:"),str("AVAudioSessionCategoryPlayback"),1,0);
 O cfg=M(C("WKWebViewConfiguration"),"new");
 if(can(cfg,"setMediaTypesRequiringUserActionForPlayback:"))((void(*)(O,O,U))api.msg)(cfg,S("setMediaTypesRequiringUserActionForPlayback:"),0);
 else if(can(cfg,"setRequiresUserActionForMediaPlayback:"))((void(*)(O,O,Bool))api.msg)(cfg,S("setRequiresUserActionForMediaPlayback:"),0);
 ((void(*)(O,O,Bool))api.msg)(cfg,S("setAllowsInlineMediaPlayback:"),1);
 O ucc=M(cfg,"userContentController");
 B(ucc,"addScriptMessageHandler:name:",self,str("skok"));
 O url0=saveURL();
 O saved=url0?((O(*)(O,O,O,U,O))api.msg)(C("NSString"),S("stringWithContentsOfURL:encoding:error:"),url0,4,0):0;
 if(saved){
  O src=A(A(str("window.SKOK_SAVED="),"stringByAppendingString:",saved),"stringByAppendingString:",str(";"));
  O script=((O(*)(O,O,O,long,Bool))api.msg)(M(C("WKUserScript"),"alloc"),S("initWithSource:injectionTime:forMainFrameOnly:"),src,0,1);
  A(ucc,"addUserScript:",script);
 }
 B(ucc,"addScriptMessageHandler:name:",self,str("straznik"));
 O rewards=readText(docURL("straznik-nagrody.json"));
 O rsrc=A(A(str("window.STRAZNIK_NAGRODY="),"stringByAppendingString:",rewards?rewards:str("null")),"stringByAppendingString:",str(";"));
 A(ucc,"addUserScript:",((O(*)(O,O,O,long,Bool))api.msg)(M(C("WKUserScript"),"alloc"),S("initWithSource:injectionTime:forMainFrameOnly:"),rsrc,0,1));
 O web=((O(*)(O,O,Rect,O))api.msg)(M(C("WKWebView"),"alloc"),S("initWithFrame:configuration:"),r,cfg);
 ((void(*)(O,O,U))api.msg)(web,S("setAutoresizingMask:"),18);
 api.web=web;
 A(vc,"setView:",web);
 A(win,"setRootViewController:",vc);
 M(win,"makeKeyAndVisible");
 O url=B(M(C("NSBundle"),"mainBundle"),"URLForResource:withExtension:",str("index"),str("html"));
 B(web,"loadFileURL:allowingReadAccessToURL:",url,M(url,"URLByDeletingLastPathComponent"));
 return 1;
}
__attribute__((section(".entry"))) int entry(int argc,char **argv){
 M(C("NSAutoreleasePool"),"new");
 O d=api.allocate(C("UIResponder"),"SkokDelegate",0);
 api.method(d,S("application:didFinishLaunchingWithOptions:"),launch,"c@:@@");
 api.method(d,S("window"),getWindow,"@@:");
 api.method(d,S("userContentController:didReceiveScriptMessage:"),received,"v@:@@");
 api.method(d,S("setWindow:"),setWindow,"v@:@");
 api.method(d,S("straznikTick:"),straznikTick,"v@:@");
 api.reg(d);
 return api.run(argc,argv,0,str("SkokDelegate"));
}
