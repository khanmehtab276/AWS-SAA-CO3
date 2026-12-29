## Create a bucket

```sh
aws s3 mb s3://bucket-policy-example-ab4324
```

## Create bucket policy

```sh
aws s3api put-bucket-policy \
    --bucket bucket-policy-example-ab4324 \
    --policy file://policy.json
```

### In the other account access the bucket

```sh
touch testfile.txt
aws s3 cp testfile.txt s3://bucket-policy-example-ab4324 --profile s3-practice # created new account with AWS Organisations for Cross Account Access and edited my ~/.aws/config file for practicing
aws s3 ls s3://bucket-policy-example-ab4324 --profile s3-practice
```

## Cleanup

```sh
aws s3 rm s3://bucket-policy-example-ab4324/testfile.txt
aws s3 rb s3://bucket-policy-example-ab4324
```