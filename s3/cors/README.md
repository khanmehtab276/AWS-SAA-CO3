## Create a bucket

```sh
aws s3 mb s3://cors-fun-ab3243
```

## Change block public access

```sh
aws s3api put-public-access-block \
    --bucket cors-fun-ab3243 \
    --public-access-block-configuration BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=false,RestrictPublicBuckets=false
```

## Create a bucket policy

```sh
aws s3api put-bucket-policy \
    --bucket cors-fun-ab3243 \
    --policy file://policy.json
```

## Turn on static website hosting

```sh
aws s3api put-bucket-website \
    --bucket cors-fun-ab3243 \
    --website-configuration file://website.json
```

## Upload our index.html file and include a resource that would be cross-origin

```sh
aws s3 cp index.html s3://cors-fun-ab3243
```

## View the website and check if index.html is there

```sh
http://cors-fun-ab3243.s3-website.ap-south-1.amazonaws.com

http://cors-fun-ab3243.s3-website-ap-south-1.amazonaws.com # Other regions might use "-" betweeen the website and region
```

## Apply a CORS policy

```sh
aws s3api put-bucket-cors \
    --bucket cors-fun-ab3243 \
    --cors-configuration file://cors.json
```

## Cleanup

```sh
aws s3 rm s3://cors-fun-ab3243/index.html
aws s3 rb s3://cors-fun-ab3243
```