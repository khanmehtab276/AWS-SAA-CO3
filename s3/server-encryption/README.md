## Create a bucket

```sh
aws s3 mb s3://encryption-fun-ab432
```

### Create a file

```sh
echo "Hello World!" > hello.txt
aws s3 cp hello.txt s3://encryption-fun-ab432
```

### Put object with encryption of SSE-KMS

```sh
aws s3api put-object \
    --bucket encryption-fun-ab432 \
    --key hello.txt \
    --body hello.txt \
    --server-side-encryption aws:kms \
    --ssekms-key-id alias/aws/s3
```

### Put bucket encryption enabled for SSE-C

```sh
aws s3api put-bucket-encryption \
    --bucket encryption-fun-ab432 \
    --server-side-encryption-configuration '{
    "Rules": [{
      "BlockedEncryptionTypes": {
        "EncryptionType": ["NONE"]
      }
    }]
  }'
```

### Put object with encryption of SSE-C(Option 1)

```sh
export BASE64_ENCODED_KEY=$(openssl rand -base64 32)
echo $BASE64_ENCODED_KEY
export MD5_VALUE=$(echo -n $BASE64_ENCODED_KEY | base64 -d | openssl dgst -md5 -binary | base64)

aws s3api put-object \
    --bucket encryption-fun-ab432 \
    --key hello.txt \
    --body hello.txt \
    --sse-customer-algorithm AES256 \
    --sse-customer-key $BASE64_ENCODED_KEY \
    --sse-customer-key-md5 $MD5_VALUE
```
### Put object with encryption of SSE-C(Option 2)

```sh
openssl rand -out ssec.key 32

aws s3 cp hello.txt s3://encryption-fun-ab432/hello.txt \
    --sse-c AES256 \
    --sse-c-key fileb://ssec.key
```