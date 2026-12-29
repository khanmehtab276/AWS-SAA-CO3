## Create a new bucket

```sh
aws s3api create-bucket --bucket acl-example-ab-3455 --region ap-south-1
```

## Turn off Block Public Access for ACLs

```sh
aws s3api put-public-access-block \
    --bucket acl-example-ab-3455 \
    --public-access-block-configuration BlockPublicAcls=false,IgnorePublicAcls=false,BlockPublicPolicy=true,RestrictPublicBuckets=true
```

```sh
aws s3api get-public-access-block --bucket acl-example-ab-3455
```

## Change Bucket Ownership

```sh
aws s3api put-bucket-ownership-controls \
    --bucket acl-example-ab-3455 \
    --ownership-controls="Rules=[{ObjectOwnership=BucketOwnerPreferred}]"
```

```sh
aws s3api get-bucket-ownership-controls \
    --bucket acl-example-ab-3455
```