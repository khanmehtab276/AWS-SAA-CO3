## Create our Bucket

```sh
aws s3 mb s3://prefixes-fun-ab-4133
```

## Create our Folder

```sh
aws s3api put-object --bucket prefixes-fun-ab-4133 --key hello/
```

## Create many Folders

```sh
aws s3api put-object --bucket prefixes-fun-ab-4133 --key Lorem/ipsum/dolor/sit/amet/consectetur/adipiscg/elit/Quisque/varius/egestas/ultricies/Nullam/ac/lectus/vel/felis/consequat/luctus/Curabitur/vel/odio/tortor/Donec/urna/erat/condimentum/ut/dolor/id/auctor/tcidunt/est/Praesent/ultricies/tempor/libero/at/rhoncus/purus/luctus/eget/Vestibulum/fibus/aliquet/justo/nec/terdum/Donec/cursus/fermentum/mauris/ut/frgilla/Sed/congue/nec/neque/id/mattis/Donec/ex/urna/molestie/sed/sagittis/aliquam/ultricies/eget/nulla/Maecenas/nec/hendrerit/elit/Morbi/eget/augue/ex/rhoncus/faucibus/Vestibulum/ante/ipsum/primis//faucibus/orci/luctus/et/ultrices/posuere/cubilia/curae/Lorem/ipsum/dolor/sit/amet/consectetur/adipiscg/elit/Sed/eleifend/pulvar/frgilla/Donec/eleifend/felis/magna/et/congue/purus/rutrum/nec/Vivamus/mattis/velit/accumsan/dui/pharetra/egestas/teger/sed/euismod/justo/Pellentesque/nec/est/pellentesque/ullamcorper/turpis/et/rhoncus/felis/Aenean/felis/nunc/imperdiet/ac/quam/et/fermentum/bibendum/nibh/Nulla/id/eros/gravida/bibendum/tellus/id/cursus/sapien/
```
