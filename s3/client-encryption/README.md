## Create a bucket

```sh
aws s3 mb s3://encryption-client-ab324
```

### Run our SDK ruby script

```sh
bundle exec ruby encrypt.rb
```

### Cleanup

```sh
aws s3 rm s3://encryption-client-ab324/hello.txt
aws s3 rb s3://encryption-client-ab324
```