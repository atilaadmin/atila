package main


//detect service

import (

//"time"
"strings"
"net/http"
"io/ioutil"
"fmt"

)



func  html(url  string ) {



cli := http.Client{}

req , err_get := cli.Get(  url )

fmt.Println(err_get)

if err_get != nil { return }

resp , err_rd := ioutil.ReadAll(req.Body)

if err_rd  !=  nil { return}

resp_str := string(resp)

if strings.Contains(resp_str , "/_next/static/") {
if strings.Contains(resp_str, "$undefined") {
if strings.Contains(resp_str , "/script"){
//detect react 

fmt.Println("react detected")

cve_2025_55182( url )

}}}


if strings.Contains(resp_str, "GitLab") {
if strings.Contains(resp_str , "<title>" ) {
if strings.Contains(resp_str, "/script"){
//detect gitlab

fmt.Println("gitlab detected")

cve_2021_22205(url)


}}}


if strings.Contains(resp_str , "WHM") {
if strings.Contains(resp_str, "<title>") {
if strings.Contains(resp_str, "cpanel"){
if strings.Contains(resp_str, "login") {
//detect  cpanel  whm
//cve not tested  por me
fmt.Println("cpanel detected")



cpanel(url)



}}}}



}






