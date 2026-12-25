## Create a bucket

```sh
aws s3 mb s3://metadata-fun-ab-3244
```

### Create a new file

```sh
echo "Hello Mars!" > hello.txt
```

## Create file with metadata

```sh
aws s3api put-object --bucket metadata-fun-ab-3244 --key hello.txt --metadata Planet=Mars --content-type text/plain
```

## Get Metadata through head object

```sh
aws s3api head-object --bucket metadata-fun-ab-3244 --key hello.txt
```