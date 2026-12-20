package tr.superloto.pano;

import android.app.Activity;
import android.os.Bundle;
import android.webkit.*;
import android.net.Uri;
import android.content.Intent;
import android.util.Base64;
import android.view.*;
import java.io.*;
import java.net.*;

public class Main extends Activity {
    private WebView web;
    private static final String ROOT="https://github.com/murattksz-hue/Super-Loto/";
    private static final String RAW="https://raw.githubusercontent.com/murattksz-hue/Super-Loto/main/android/";
    private static final String HOME="https://appassets.androidplatform.net/";
    private volatile boolean busy;

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        web = new WebView(this);
        web.setBackgroundColor(0xff0c181a);
        web.setOnApplyWindowInsetsListener((v,i)->{
            v.setPadding(i.getSystemWindowInsetLeft(),i.getSystemWindowInsetTop(),
                         i.getSystemWindowInsetRight(),i.getSystemWindowInsetBottom());
            return i.consumeSystemWindowInsets();
        });
        WebSettings s=web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        web.setWebViewClient(new WebViewClient(){
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r){return true;}
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r){
                String u=r.getUrl().toString();
                for(String name:new String[]{"index.html","app.js","style.css","data.json"}){
                    if(u.equals(HOME+name)) try {
                        String mime=name.endsWith("js")?"application/javascript":name.endsWith("css")?"text/css":
                            name.endsWith("json")?"application/json":"text/html";
                        return new WebResourceResponse(mime,"utf-8",getAssets().open(name));
                    }catch(IOException ignored){}
                }
                return new WebResourceResponse("text/plain","utf-8",null);
            }
        });
        web.addJavascriptInterface(this,"Loto");
        setContentView(web);
        web.loadUrl(HOME+"index.html");
    }

    @JavascriptInterface public synchronized void refresh(){
        if(busy)return;
        busy=true;
        new Thread(()->{
            String result="null";
            HttpURLConnection conn=null;
            try{
                conn=(HttpURLConnection)new URL(RAW+"assets/data.json").openConnection();
                conn.setConnectTimeout(8000);
                conn.setReadTimeout(12000);
                conn.setInstanceFollowRedirects(false);
                conn.setUseCaches(false);
                if(conn.getResponseCode()!=200)throw new IOException();
                try(InputStream in=conn.getInputStream(); ByteArrayOutputStream out=new ByteArrayOutputStream()){
                    byte[] buf=new byte[8192];
                    int n;
                    while((n=in.read(buf))!=-1){
                        out.write(buf,0,n);
                        if(out.size()>2000000)throw new IOException();
                    }
                    result="'"+Base64.encodeToString(out.toByteArray(),Base64.NO_WRAP)+"'";
                }
            }catch(IOException ignored){}
            finally{if(conn!=null)conn.disconnect();busy=false;}
            final String call="window.updated && window.updated("+result+")";
            runOnUiThread(()->{if(!isDestroyed())web.evaluateJavascript(call,null);});
        }).start();
    }
    @JavascriptInterface public void open(boolean download){
        runOnUiThread(()->{
            try { startActivity(new Intent(Intent.ACTION_VIEW,Uri.parse(download?
                ROOT+"blob/main/android/dist/SuperLoto.apk?raw=true":ROOT+"tree/main/arastirma"))); }
            catch(android.content.ActivityNotFoundException ignored){}
        });
    }
    @Override public void onResume(){
        super.onResume();
        if(web!=null)web.evaluateJavascript("window.wake && window.wake()",null);
    }
    @Override public void onBackPressed(){
        web.evaluateJavascript("window.back && window.back()",v->{if(!"true".equals(v))finish();});
    }
    @Override public void onDestroy(){
        web.removeJavascriptInterface("Loto");
        web.destroy();
        super.onDestroy();
    }
}
