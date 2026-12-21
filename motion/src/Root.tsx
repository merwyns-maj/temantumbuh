import {Composition} from 'remotion';
import {AsipMl, asipDuration} from './AsipMl';
import {AlergiMpasi, alergiDuration} from './AlergiMpasi';
import {GigiUrutan, gigiDuration} from './GigiUrutan';
import {MainLantai, lantaiDuration} from './MainLantai';
import {BukuBicara, bukuDuration} from './BukuBicara';
import {PastaFluoride, pastaDuration} from './PastaFluoride';
import {LihatJelas, LihatJelasCover, lihatDuration} from './LihatJelas';
import {Mudik, MudikCover, mudikDuration} from './Mudik';
import {LingkarKepala, LingkarKepalaCover, lingkarDuration} from './LingkarKepala';
import {HariIbu, HariIbuCover, ibuDuration} from './HariIbu';
export const RemotionRoot = () => (
  <>
    <Composition id="AsipMl" component={AsipMl} durationInFrames={asipDuration()} fps={30} width={1080} height={1920} />
    <Composition id="AlergiMpasi" component={AlergiMpasi} durationInFrames={alergiDuration()} fps={30} width={1080} height={1920} />
    <Composition id="GigiUrutan" component={GigiUrutan} durationInFrames={gigiDuration()} fps={30} width={1080} height={1920} />
    <Composition id="MainLantai" component={MainLantai} durationInFrames={lantaiDuration()} fps={30} width={1080} height={1920} />
    <Composition id="BukuBicara" component={BukuBicara} durationInFrames={bukuDuration()} fps={30} width={1080} height={1920} />
    <Composition id="PastaFluoride" component={PastaFluoride} durationInFrames={pastaDuration()} fps={30} width={1080} height={1920} />
    <Composition id="LihatJelas" component={LihatJelas} durationInFrames={lihatDuration()} fps={30} width={1080} height={1920} />
    <Composition id="LihatJelasCover" component={LihatJelasCover} durationInFrames={1} fps={30} width={1080} height={1920} />
    <Composition id="Mudik" component={Mudik} durationInFrames={mudikDuration()} fps={30} width={1080} height={1920} />
    <Composition id="MudikCover" component={MudikCover} durationInFrames={1} fps={30} width={1080} height={1920} />
    <Composition id="LingkarKepala" component={LingkarKepala} durationInFrames={lingkarDuration()} fps={30} width={1080} height={1920} />
    <Composition id="LingkarKepalaCover" component={LingkarKepalaCover} durationInFrames={1} fps={30} width={1080} height={1920} />
    <Composition id="HariIbu" component={HariIbu} durationInFrames={ibuDuration()} fps={30} width={1080} height={1920} />
    <Composition id="HariIbuCover" component={HariIbuCover} durationInFrames={1} fps={30} width={1080} height={1920} />
  </>
);
