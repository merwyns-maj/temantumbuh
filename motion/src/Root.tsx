import {Composition} from 'remotion';
import {AsipMl, asipDuration} from './AsipMl';
import {AlergiMpasi, alergiDuration} from './AlergiMpasi';
import {GigiUrutan, gigiDuration} from './GigiUrutan';
import {MainLantai, lantaiDuration} from './MainLantai';
import {BukuBicara, bukuDuration} from './BukuBicara';
import {PastaFluoride, pastaDuration} from './PastaFluoride';
import {LihatJelas, LihatJelasCover, lihatDuration} from './LihatJelas';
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
  </>
);
