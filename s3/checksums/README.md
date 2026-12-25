## Create a new s3 bucket

```md
aws s3 mb s3://checksums-examples-ab-43242
```

## Create a file that we will do a checksum on

```
echo "Hello Mars!" > myfile.txt
```

## Upload our file and look at its checsums

```
aws s3 cp myfile.txt s3://checksums-examples-ab-43242

aws s3api head-object \
    --bucket checksums-examples-ab-43242 \
    --key myfile.txt --checksum-mode ENABLED \
    --query "{Type:ChecksumType,CRC64NVME:ChecksumCRC64NVME}"
```

## Change the checksum of the our file

```
aws s3 cp s3://checksums-examples-ab-43242/myfile.txt s3://checksums-examples-ab-43242/myfile.txt \
    --checksum-algorithm SHA1 \
    --content-type text/plain \
    --metadata-directive REPLACE
```