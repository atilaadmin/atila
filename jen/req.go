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

if strings.Contains(resp_str, "9Router") {
if strings.Contains(resp_str, "Infrastructure") {
if strings.Contains(resp_str, "manifest.webmanifest") {
//detect 9router (unauthenticated MCP custom plugin RCE)

fmt.Println("9router detected")

router9(url)

}}}


if strings.Contains(resp_str , "/_next/static/") {
if strings.Contains(resp_str, "$undefined") {
if strings.Contains(resp_str , "/script"){
if !strings.Contains(resp_str, "9Router") {
//detect react 

fmt.Println("react detected")

cve_2025_55182( url )

}}}}


if strings.Contains(resp_str, "GitLab") {
if strings.Contains(resp_str , "<title>" ) {
if strings.Contains(resp_str, "/script"){
//detect gitlab

fmt.Println("gitlab detected")

cve_2021_22205(url)


}}}



if strings.Contains(resp_str, "Gitea") {
if strings.Contains(resp_str , "/assets/js/index"){
//detect gitea

fmt.Println("gitea detected")

gitea(url)


}}


if strings.Contains(resp_str, "Drupal") {
if strings.Contains(resp_str , "drupal.org"){
//detect drupal (CVE-2018-7600)

fmt.Println("drupal detected")

drupal(url)


}}


}






