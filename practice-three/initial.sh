#!/bin/sh

line=
IFS= read -r line || :
printf '%.1s\n' "$line"
